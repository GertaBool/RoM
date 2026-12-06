# Query: how a special unit type's carrier flags are loaded from XML and merged from modules

From CvSpecialUnitInfo::read(CvXMLLoadUtility*), CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*); callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 21 functions.

Not expanded (calls below depth 1): CvInfoBase::read(CvXMLLoadUtility*) [4938] (52 below); CvXMLLoadUtility::GetChildXmlValByName(bool*, char const*, bool) [10562] (9 below); CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool) [10914] (30 below); CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, int) [10911] (30 below); CvString::CvString(char const*) [9075] (1 below); CvString::format(char const*, ...) [9101] (9 below); CvWString::CvWString(unsigned short const*) [9092] (1 below); CvWString::format(unsigned short const*, ...) [9099] (9 below); CvInfoBase::copyNonDefaults(CvInfoBase*) [5730] (60 below)

## CvSpecialUnitInfo::read(CvXMLLoadUtility*) [5994] CvInfos.cpp:7113-7127 (depth 0)
    7114: if (!CvInfoBase::read(pXML))
    7116: return false;
    7126: return true;
    calls: CvInfoBase::read(CvXMLLoadUtility*); CvXMLLoadUtility::GetChildXmlValByName(bool*, char const*, bool); CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool); CvGlobals::getNumTraitInfos(); CvGlobals::getInstance(); CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, int)

## CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*) [5995] CvInfos.cpp:7134-7163 (depth 0)
    7145: if (isValid() == bDefault) m_bValid = pClassInfo->isValid();
    7146: if (isCityLoad() == bDefault) m_bCityLoad = pClassInfo->isCityLoad();
    7148: for ( int i = 0; i < NUM_UNITAI_TYPES; i++ )
    7150: if ( m_pbCarrierUnitAITypes[i] == bDefault )
    7156: for ( int i = 0; i < GC.getNumTraitInfos(); i++ )
    7158: if ( m_piProductionTraits[i] == iDefault )
    calls: CvString::CvString(char const*); CvString::~CvString(); CvString::GetCString() const; CvString::format(char const*, ...); CvWString::CvWString(unsigned short const*); CvWString::~CvWString(); CvWString::format(unsigned short const*, ...); CvWString::GetCString() const; CvInfoBase::copyNonDefaults(CvInfoBase*); CvSpecialUnitInfo::isValid() const; CvSpecialUnitInfo::isCityLoad() const; CvSpecialUnitInfo::isCarrierUnitAIType(int) const; CvGlobals::getNumTraitInfos(); CvGlobals::getInstance(); CvSpecialUnitInfo::getProductionTraits(int) const

## CvInfoBase::read(CvXMLLoadUtility*) [4938] CvInfos.cpp:220-339 (depth 1, from CvSpecialUnitInfo::read(CvXMLLoadUtility*))
    224: if (!pXML->SkipToNextVal())
    226: return false;
    241: if (!GC.isAnyDependency() )
    246: if ( GC.getTypeDependency() )
    251: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"AndDependencyTypes"))
    257: if (pXML->GetChildXmlVal(szTextVal))
    261: for ( int iI = 1; iI < iNumChildren; iI++ )
    263: if (pXML->GetNextXmlVal(szTextVal))
    267: else
    269: break;
    277: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"OrDependencyTypes"))
    283: if (pXML->GetChildXmlVal(szTextVal))
    287: for ( int iI = 1; iI < iNumChildren; iI++ )
    289: if (pXML->GetNextXmlVal(szTextVal))
    293: else
    295: break;
    303: if ( GC.isAnyDependency() )
    305: return false;
    338: return true;
    calls: CvString::CvString(); CvXMLLoadUtility::SkipToNextVal(); CvString::~CvString(); CvXMLLoadUtility::MapChildren(); CvXMLLoadUtility::GetChildXmlValByName(bool*, char const*, bool); CvXMLLoadUtility::GetChildXmlValByName(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char const*, char*); CvGlobals::isAnyDependency(); CvGlobals::getInstance(); CvGlobals::resetDependencies(); CvGlobals::getTypeDependency(); CvGlobals::setAnyDependency(bool); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvGlobals::getDLLIFace(); CvXMLLoadUtility::GetXML(); CvDLLXmlIFaceBase::GetNumChildren(…); CvXMLLoadUtility::GetChildXmlVal(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char*); CvGlobals::setAndDependencyTypes(char const*); CvString::operator char const *() const; CvXMLLoadUtility::GetNextXmlVal(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char*); CvDLLXmlIFaceBase::SetToParent(…); CvGlobals::setOrDependencyTypes(char const*); CvXMLLoadUtility::GetChildXmlValByName(std::basic_string<unsigned short, std::char_traits<unsigned short>, std::allocator<unsigned short>>&, char const*, unsigned short*); operator new(unsigned int); CvGlobals::getModDir(); CvXMLLoadUtilityModTools::setLocationName(CvString*, char const*); operator delete(void*)

## CvXMLLoadUtility::GetChildXmlValByName(bool*, char const*, bool) [10562] CvXMLLoadUtilityGet.cpp:1175-1218 (depth 1, from CvSpecialUnitInfo::read(CvXMLLoadUtility*))
    1186: if (iNumChildrenByTagName == 1)
    1188: if (gDLL->getXMLIFace()->SetToChildByTagName(m_pFXml,szName))
    1191: if (SkipToNextVal())
    1196: return true;
    1199: else
    1203: return false;
    1207: else
    1210: return false;
    1213: else
    1216: return false;
    calls: CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetLastNodeValue(…); CvDLLXmlIFaceBase::SetToParent(…)

## CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool) [10914] CvXMLLoadUtilitySet.cpp:3082-3138 (depth 1, from CvSpecialUnitInfo::read(CvXMLLoadUtility*))
    3089: if(!(0 < iInfoBaseLength))
    3096: if (gDLL->getXMLIFace()->SetToChildByTagName(m_pFXml,szRootTagName))
    3098: if (SkipToNextVal())
    3102: if (0 < iNumSibs)
    3104: if(!(iNumSibs <= iInfoBaseLength))
    3110: if (gDLL->getXMLIFace()->SetToChild(m_pFXml))
    3112: for (i=0;i<iNumSibs;i++)
    3114: if (GetChildXmlVal(szTextVal))
    3117: if (iIndexVal != -1)
    3125: if (!gDLL->getXMLIFace()->NextSibling(m_pFXml))
    3127: break;
    calls: CvGlobals::getCurrentXMLFile(); CvGlobals::getInstance(); CvString::GetCString() const; CvDLLUtilityIFaceBase::MessageBoxA(…); CvGlobals::getDLLIFace(); CvXMLLoadUtility::InitList<bool>(bool**, int, bool); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetNumChildren(…); CvDLLXmlIFaceBase::SetToChild(…); CvXMLLoadUtility::GetChildXmlVal(char*, char*); CvXMLLoadUtility::FindInInfoClass(char const*, bool); CvXMLLoadUtility::GetNextXmlVal(bool*, bool); CvDLLXmlIFaceBase::SetToParent(…); CvDLLXmlIFaceBase::NextSibling(…)

## CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, int) [10911] CvXMLLoadUtilitySet.cpp:2927-2984 (depth 1, from CvSpecialUnitInfo::read(CvXMLLoadUtility*))
    2934: if (0 > iInfoBaseLength)
    2941: if (gDLL->getXMLIFace()->SetToChildByTagName(m_pFXml,szRootTagName))
    2943: if (SkipToNextVal())
    2947: if (0 < iNumSibs)
    2949: if(!(iNumSibs <= iInfoBaseLength))
    2955: if (gDLL->getXMLIFace()->SetToChild(m_pFXml))
    2957: for (i=0;i<iNumSibs;i++)
    2959: if (GetChildXmlVal(szTextVal))
    2963: if (iIndexVal != -1)
    2971: if (!gDLL->getXMLIFace()->NextSibling(m_pFXml))
    2973: break;
    calls: CvGlobals::getCurrentXMLFile(); CvGlobals::getInstance(); CvString::GetCString() const; CvDLLUtilityIFaceBase::MessageBoxA(…); CvGlobals::getDLLIFace(); CvXMLLoadUtility::InitList<int>(int**, int, int); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetNumChildren(…); CvDLLXmlIFaceBase::SetToChild(…); CvXMLLoadUtility::GetChildXmlVal(char*, char*); CvXMLLoadUtility::FindInInfoClass(char const*, bool); CvXMLLoadUtility::GetNextXmlVal(int*, int); CvDLLXmlIFaceBase::SetToParent(…); CvDLLXmlIFaceBase::NextSibling(…)

## CvInfoBase::copyNonDefaults(CvInfoBase*) [5730] CvInfos.cpp:347-389 (depth 1, from CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*))
    351: if ( m_bGraphicalOnly == false )
    356: if ( getType() == NULL )
    360: else if ( getType() == cDefault )
    365: if ( getCivilopediaKey() == NULL || getCivilopediaKey() == wDefault)
    370: if ( getHelpKey() == NULL || getHelpKey() == wDefault )
    375: if ( getStrategyKey() == NULL || getStrategyKey() == wDefault)
    380: if ( getButton() == NULL || getButton() == cDefault)
    385: if ( getTextKeyWide() == NULL || getTextKeyWide() == wDefault )
    calls: CvString::CvString(char const*); CvString::~CvString(); CvString::GetCString() const; CvString::format(char const*, ...); CvWString::CvWString(unsigned short const*); CvWString::~CvWString(); CvWString::format(unsigned short const*, ...); CvWString::GetCString() const; CvInfoBase::isGraphicalOnly() const; CvInfoBase::getType() const; CvString::operator=(char const*); CvInfoBase::getCivilopediaKey() const; CvWString::operator=(unsigned short const*); CvInfoBase::getHelpKey() const; CvInfoBase::getStrategyKey() const; CvInfoBase::getButton() const; CvInfoBase::getTextKeyWide() const; CvBuildingInfo::getButton() const; CvCivilizationInfo::getButton() const; CvImprovementInfo::getButton() const; CvBonusInfo::getButton() const; CvFeatureInfo::getButton() const; CvTerrainInfo::getButton() const; CvLeaderHeadInfo::getButton() const; CvUnitInfo::getButton() const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvGlobals::getNumTraitInfos() [3156] CvGlobals.cpp:1509-1511 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvString::CvString(char const*) [9075] CvString.h:206-206 (depth 1)
    CvString::~CvString() [9078] CvString.h:209-209 (depth 1)
    CvString::GetCString() const [9088] CvString.h:242-242 (depth 1)
    CvString::format(char const*, ...) [9101] CvString.h:482-489 (depth 1)
    CvWString::CvWString(unsigned short const*) [9092] CvString.h:26-26 (depth 1)
    CvWString::~CvWString() [9096] CvString.h:34-34 (depth 1)
    CvWString::format(unsigned short const*, ...) [9099] CvString.h:435-442 (depth 1)
    CvWString::GetCString() const [9103] CvString.h:52-52 (depth 1)
    CvSpecialUnitInfo::isValid() const [5990] CvInfos.cpp:7087-7089 (depth 1)
    CvSpecialUnitInfo::isCityLoad() const [5991] CvInfos.cpp:7092-7094 (depth 1)
    CvSpecialUnitInfo::isCarrierUnitAIType(int) const [5992] CvInfos.cpp:7099-7103 (depth 1)
    CvSpecialUnitInfo::getProductionTraits(int) const [5993] CvInfos.cpp:7106-7110 (depth 1)