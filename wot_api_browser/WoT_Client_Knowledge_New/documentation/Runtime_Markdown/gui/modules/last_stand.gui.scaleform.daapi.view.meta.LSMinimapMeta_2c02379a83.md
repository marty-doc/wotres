# last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:30

## Objects

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSMinimapMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ClassicMinimapComponent", 
    "LSMinimapMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setupPlugins", 
    "getMinimapDimensions", 
    "hasMinimapGrid"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setZoomModeS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.getMinimapDimensions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.ClassicMinimapComponent.hasMinimapGrid (Runtime class dictionary)