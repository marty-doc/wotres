# gui.Scaleform.daapi.view.lobby.goodie_info_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.goodie_info_window
- **Objects:** 23
- **Updated:** 2026-12-02 11:01:24

## Objects

### gui.Scaleform.daapi.view.lobby.goodie_info_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/goodie_info_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GoodieInfoMeta", 
    "GoodieInfoWindow", 
    "IGoodiesCache", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "goodiesCache", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicense (Runtime class dictionary)