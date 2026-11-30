// The mod's Python, run for real (HARNESS_PYTHON): what the game executable does for Python, done
// inside the harness DLL build, which links the real python24 and boost_python import libraries.
// HH_pyInit starts the interpreter, creates CvPythonExtensions and publishes the DLL's classes into it
// (DLLPublishToPython, as the executable calls it), then runs the harness's boot script
// (harness_boot.py: module path, stand-ins for the executable-only classes, CvAppInterface.init).
// HH_pyMakeArgs and HH_pyCall serve CvDLLPythonIFaceBase::MakeFunctionArgs and callFunction for the
// harness executable (engine.cpp). A function is called as the executable calls it: with the argument
// tuple as its one argument, or with none.
#include "CvGameCoreDLL.h"
#include "CvEventReporter.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

DllExport void DLLPublishToPython();

namespace
{
	bool g_bPython = false;
	FILE* g_pPyLog = NULL;

	void logPythonError(const char* szModule, const char* szFxn)
	{
		if (!PyErr_Occurred()) return;
		// The harness has no map script (getMapScriptModule): its absence is not an error.
		if (strcmp(szModule, "harness") == 0 && PyErr_ExceptionMatches(PyExc_ImportError)) { PyErr_Clear(); return; }
		PySys_WriteStderr("python error in %s.%s\n", szModule, szFxn);
		PyErr_Print();   // to sys.stderr, which harness_boot.py points at the Python log
		PyErr_Clear();
	}

	PyObject* function(const char* szModule, const char* szFxn)
	{
		PyObject* pModule = PyImport_ImportModule(const_cast<char*>(szModule));
		if (pModule == NULL) { logPythonError(szModule, "<import>"); return NULL; }
		PyObject* pFxn = PyObject_HasAttrString(pModule, const_cast<char*>(szFxn)) ? PyObject_GetAttrString(pModule, const_cast<char*>(szFxn)) : NULL;
		Py_DECREF(pModule);
		return pFxn;
	}
}

// 1 when the interpreter, CvPythonExtensions and the boot script are up.
extern "C" __declspec(dllexport) int HH_pyInit(const char* szBootFile, const char* szLogFile)
{
	if (g_bPython) return 1;
	g_pPyLog = fopen((std::string(szLogFile) + ".boot").c_str(), "w");
	Py_Initialize();
	PyObject* pModule = Py_InitModule(const_cast<char*>("CvPythonExtensions"), NULL);
	if (pModule == NULL) return 0;
	{
		boost::python::scope kScope(boost::python::object(boost::python::handle<>(boost::python::borrowed(pModule))));
		DLLPublishToPython();
	}
	FILE* pBoot = fopen(szBootFile, "r");
	if (pBoot == NULL) { if (g_pPyLog) fprintf(g_pPyLog, "no boot script %s\n", szBootFile); return 0; }
	const int iRet = PyRun_SimpleFile(pBoot, const_cast<char*>(szBootFile));
	fclose(pBoot);
	g_bPython = (iRet == 0);
	if (g_pPyLog) { fprintf(g_pPyLog, "boot %s\n", g_bPython ? "ok" : "failed"); fclose(g_pPyLog); g_pPyLog = NULL; }
	return g_bPython ? 1 : 0;
}

// The executable owns argument tuples: the DLL's objects (CyArgsList, makePythonObject) each carry
// one reference for it, which the tuple takes over.
extern "C" __declspec(dllexport) PyObject* HH_pyMakeArgs(void** args, int argc)
{
	PyObject* pTuple = PyTuple_New(argc < 0 ? 0 : argc);
	for (int i = 0; i < argc; ++i)
	{
		PyObject* p = (PyObject*)args[i];
		if (p == NULL) { p = Py_None; Py_INCREF(p); }
		PyTuple_SetItem(pTuple, i, p);
	}
	return pTuple;
}

// Result kinds of callFunction: 0 none, 1 long, 2 CvString, 3 CvWString, 4 vector<byte>, 5 vector<int>,
// 6 int array (out: int*, size in *piSize), 7 vector<float>. Returns 1 when the function exists and
// ran without an exception; the result is written only then.
extern "C" __declspec(dllexport) int HH_pyCall(const char* szModule, const char* szFxn, PyObject* pArgs, int iKind, void* pOut, int* piSize)
{
	if (!g_bPython) return 0;
	PyObject* pFxn = function(szModule, szFxn);
	if (pFxn == NULL) { PyErr_Clear(); return 0; }
	PyObject* pResult = (pArgs != NULL) ? PyObject_CallFunctionObjArgs(pFxn, pArgs, NULL) : PyObject_CallObject(pFxn, NULL);
	Py_DECREF(pFxn);
	if (pArgs != NULL) Py_DECREF(pArgs);   // the call consumes the tuple, as the executable's does
	if (pResult == NULL) { logPythonError(szModule, szFxn); return 0; }
	switch (iKind)
	{
	case 1:
		if (pOut != NULL)
		{
			long l = 0;
			if (PyInt_Check(pResult) || PyLong_Check(pResult)) l = PyInt_AsLong(pResult);
			else if (PyFloat_Check(pResult)) l = (long)PyFloat_AsDouble(pResult);
			else if (pResult != Py_None) l = PyObject_IsTrue(pResult);
			*(long*)pOut = l;
		}
		break;
	case 2:
		if (pOut != NULL && PyString_Check(pResult)) *(CvString*)pOut = PyString_AsString(pResult);
		break;
	case 3:
		if (pOut != NULL)
		{
			if (PyUnicode_Check(pResult))
			{
				const int n = PyUnicode_GetSize(pResult);
				std::vector<wchar_t> buf(n + 1, 0);
				PyUnicode_AsWideChar((PyUnicodeObject*)pResult, &buf[0], n);
				*(CvWString*)pOut = &buf[0];
			}
			else if (PyString_Check(pResult)) *(CvWString*)pOut = CvWString(CvString(PyString_AsString(pResult)));
		}
		break;
	case 4: case 5: case 6: case 7:
		if (PySequence_Check(pResult))
		{
			const int n = PySequence_Size(pResult);
			std::vector<double> vals;
			for (int i = 0; i < n; ++i)
			{
				PyObject* pItem = PySequence_GetItem(pResult, i);
				vals.push_back(pItem != NULL && PyFloat_Check(pItem) ? PyFloat_AsDouble(pItem) : (double)(pItem ? PyInt_AsLong(pItem) : 0));
				Py_XDECREF(pItem);
			}
			PyErr_Clear();
			if (iKind == 4 && pOut) { std::vector<byte>& v = *(std::vector<byte>*)pOut; v.clear(); for (size_t i = 0; i < vals.size(); ++i) v.push_back((byte)vals[i]); }
			if (iKind == 5 && pOut) { std::vector<int>& v = *(std::vector<int>*)pOut; v.clear(); for (size_t i = 0; i < vals.size(); ++i) v.push_back((int)vals[i]); }
			if (iKind == 7 && pOut) { std::vector<float>& v = *(std::vector<float>*)pOut; v.clear(); for (size_t i = 0; i < vals.size(); ++i) v.push_back((float)vals[i]); }
			if (iKind == 6 && pOut && piSize)
			{
				const int iMax = *piSize;
				int* p = (int*)pOut;
				int k = 0;
				for (; k < (int)vals.size() && (iMax <= 0 || k < iMax); ++k) p[k] = (int)vals[k];
				*piSize = k;
			}
		}
		break;
	default:
		break;
	}
	Py_DECREF(pResult);
	return 1;
}

extern "C" __declspec(dllexport) int HH_pyActive() { return g_bPython ? 1 : 0; }

// What the executable does once the game exists: CvAppInterface.preGameStart(), then the game start
// event through the DLL's event reporter (the DLL never reports it itself).
extern "C" __declspec(dllexport) int HH_pyGameStart()
{
	if (!g_bPython) return 0;
	// The executable always has an active player; with every seat AI the harness gives it one
	// (HARNESS_ACTIVE, default 0), as HH_setupGraphics does. BUG's alerts and screens read it.
	if (GC.getGameINLINE().getActivePlayer() == NO_PLAYER)
	{
		GC.getGameINLINE().setActivePlayer((PlayerTypes)(getenv("HARNESS_ACTIVE") != NULL ? atoi(getenv("HARNESS_ACTIVE")) : 0), false);
	}
	const int iPre = HH_pyCall("CvAppInterface", "preGameStart", NULL, 0, NULL, NULL);
	CvEventReporter::getInstance().gameStart();
	return iPre;
}

// What the executable does when a save is loaded: the Python side gets the OnLoad event with the data its own
// onSave handed to the save (here the data its onSave hands out now: the handlers' current state), so every handler
// that initialises on a load (the Revolution mod, for one) does. The saved game itself, scripted data included, is
// in the DLL's stream, which HH_loadSave has read. Returns 1 when the helper ran.
extern "C" __declspec(dllexport) int HH_pyGameLoad()
{
	if (!g_bPython) return 0;
	if (GC.getGameINLINE().getActivePlayer() == NO_PLAYER)
	{
		GC.getGameINLINE().setActivePlayer((PlayerTypes)(getenv("HARNESS_ACTIVE") != NULL ? atoi(getenv("HARNESS_ACTIVE")) : 0), false);
	}
	long l = 0;
	HH_pyCall("CvAppInterface", "preGameStart", NULL, 0, NULL, NULL);
	return HH_pyCall("CvAppInterface", "harness_on_load", NULL, 1, &l, NULL) == 1 ? (int)l : 0;
}
