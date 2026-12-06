# Query: whether CyArea getID is safe when the wrapped area is null, for BarbarianCiv on a map without water

From CyArea::getID(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CyArea::getID() [10980] (1 below)

## CyArea::getID() [10980] CyArea.cpp:43-45 (depth 0)
    44: return m_pArea ? m_pArea->getID() : -1;
    calls: CvArea::getID() const
