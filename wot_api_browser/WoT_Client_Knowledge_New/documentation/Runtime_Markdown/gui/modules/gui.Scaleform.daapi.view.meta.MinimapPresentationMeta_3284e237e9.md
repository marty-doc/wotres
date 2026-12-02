# gui.Scaleform.daapi.view.meta.MinimapPresentationMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MinimapPresentationMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:02:58

## Objects

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MinimapPresentationMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MinimapEntityMeta", 
    "MinimapPresentationMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_updatePointsS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta.as_updatePointsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addPoiS", 
    "as_addPointS", 
    "as_changeMapS", 
    "as_clearS", 
    "setMap", 
    "setMinimapData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapEntityMeta.MinimapEntityMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPoiS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, type, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPointS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, type, color, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_changeMapS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, texture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_clearS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMinimapData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID, playerTeam, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapEntityMeta.MinimapEntityMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_clearS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPoiS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMinimapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_changeMapS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta.as_updatePointsS (Runtime class dictionary)