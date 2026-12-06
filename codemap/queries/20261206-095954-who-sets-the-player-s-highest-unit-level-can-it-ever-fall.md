# Query: who sets the player's highest unit level, can it ever fall

From CvPlayer::setHighestUnitLevel(int); callees to depth 0, callers to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

## CvPlayer::setHighestUnitLevel(int) [7035] CvPlayer.cpp:10714-10717 (depth 0)

## CvUnit::setLevel(int) [9806] CvUnit.cpp:11386-11402 (caller, 1 up, from CvPlayer::setHighestUnitLevel(int))
    11387: if (getLevel() != iNewValue)
    11392: if (getLevel() > GET_PLAYER(getOwnerINLINE()).getHighestUnitLevel())
    11397: if (IsSelected())
    calls: CvUnit::getLevel() const; CvPlayer::getHighestUnitLevel() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvPlayer::setHighestUnitLevel(int); CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace()
