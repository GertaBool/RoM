# Query: is a city connected to another player's capital

From CvCity::isConnectedToCapital(PlayerTypes) const, CvPlot::isConnectedTo(CvCity const*) const, CvPlot::isConnectedToCapital(PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvCity::isConnectedToCapital(PlayerTypes) const [742] (45 below); CvPlot::isConnectedTo(CvCity const*) const [8176] (41 below); CvPlot::isConnectedToCapital(PlayerTypes) const [8177] (44 below)

## CvCity::isConnectedToCapital(PlayerTypes) const [742] CvCity.cpp:5882-5884 (depth 0)
    5883: return plot()->isConnectedToCapital(ePlayer);
    calls: CvCity::plot() const; CvPlot::isConnectedToCapital(PlayerTypes) const

## CvPlot::isConnectedTo(CvCity const*) const [8176] CvPlot.cpp:1195-1198 (depth 0)
    1197: return ((getPlotGroup(getOwnerINLINE()) == pCity->plotGroup(getOwnerINLINE())) || (getPlotGroup(pCity->getOwnerINLINE()) == pCity->plotGroup(pCity->getOwnerINLINE())));
    calls: CvCity::plotGroup(PlayerTypes) const; CvCity::getOwnerINLINE() const; CvPlot::getPlotGroup(PlayerTypes) const; CvPlot::getOwnerINLINE() const

## CvPlot::isConnectedToCapital(PlayerTypes) const [8177] CvPlot.cpp:1202-1221 (depth 0)
    1205: if (ePlayer == NO_PLAYER)
    1210: if (ePlayer != NO_PLAYER)
    1214: if (pCapitalCity != NULL)
    1216: return isConnectedTo(pCapitalCity);
    1220: return false;
    calls: CvPlot::getOwnerINLINE() const; CvPlayer::getCapitalCity() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::isConnectedTo(CvCity const*) const
