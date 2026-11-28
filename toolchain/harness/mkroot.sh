#!/bin/bash
# Lay out a game folder: harness.exe and DLLs, the mod under Mods\, base XML under BTS\.
# usage: mkroot.sh <root> <build dir from build_dll.sh> <mod checkout containing Assets> [python]
#   python: lay out the folder for HARNESS_PYTHON=1 (HarnessPython.cpp): the real python24.dll and
#   msvcr71.dll (HARNESS_PY24, a Python 2.4 install with Lib\), the SDK's real boost_python DLL
#   ($BTS_SDK_DIR/Boost-1.32.0/libs), harness_boot.py, and the base game's Python folders linked as
#   BTS\Assets\Python and Civ4\Assets\Python (HARNESS_BASE_PYTHON="<BTS Python>:<Civ4 Python>").
set -e
root=$1; dll=$2; mod=$3
source "$(dirname "$0")/env.sh"
mkdir -p "$root/Mods" "$root/BTS/Assets" "$root/logs"
rm -f "$root/Mods/Rise of Mankind" "$root/BTS/Assets/XML"
ln -s "$(readlink -f "$mod")" "$root/Mods/Rise of Mankind"
ln -s "$WORK/btsxml" "$root/BTS/Assets/XML"
cp "$WORK/obj/harness.exe" "$dll/release/CvGameCoreDLL.dll" "$WORK/out/python24.dll" "$WORK/out/boost_python-vc71-mt-1_32.dll" "$root/"
if [ "${4:-}" = python ]; then
  : "${HARNESS_PY24:?a Python 2.4 install (python24.dll, msvcr71.dll, Lib)}" "${HARNESS_BASE_PYTHON:?<BTS Python>:<Civ4 Python>}"
  cp "$HARNESS_PY24/python24.dll" "$HARNESS_PY24/msvcr71.dll" "$root/"
  cp "$BTS_SDK_DIR/Boost-1.32.0/libs/boost_python-vc71-mt-1_32.dll" "$root/"
  cp "$(dirname "$0")/harness_boot.py" "$root/"
  mkdir -p "$root/Civ4/Assets"
  rm -f "$root/BTS/Assets/Python" "$root/Civ4/Assets/Python" "$root/PythonLib"
  ln -s "$(readlink -f "${HARNESS_BASE_PYTHON%%:*}")" "$root/BTS/Assets/Python"
  ln -s "$(readlink -f "${HARNESS_BASE_PYTHON#*:}")" "$root/Civ4/Assets/Python"
  ln -s "$(readlink -f "$HARNESS_PY24/Lib")" "$root/PythonLib"
  # python24.dll looks for the standard library (Lib\os.py) next to the executable
  rm -f "$root/Lib"; ln -s "$(readlink -f "$HARNESS_PY24/Lib")" "$root/Lib"
fi
