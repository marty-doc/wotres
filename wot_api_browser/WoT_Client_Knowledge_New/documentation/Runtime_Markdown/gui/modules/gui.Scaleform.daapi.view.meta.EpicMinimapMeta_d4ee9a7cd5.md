# gui.Scaleform.daapi.view.meta.EpicMinimapMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.EpicMinimapMeta
- **Objects:** 39
- **Updated:** 2026-12-02 11:02:52

## Objects

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EpicMinimapMeta", 
    "MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapShortcutKeyCodeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, modeText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_updateSectorStateStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.onZoomModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, change)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_MinimapComponent__createComponent", 
    "_MinimapComponent__destroyComponent", 
    "_MinimapComponent__logEntryError", 
    "_createFlashComponent", 
    "_dispose", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "addEntry", 
    "applyNewSize", 
    "canChangeAlpha", 
    "delEntry", 
    "getBoundingBox", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getComponent", 
    "getImagePath", 
    "getMinimapDimensions", 
    "getPlugin", 
    "getPlugins", 
    "hasMinimapGrid", 
    "invoke", 
    "isModalViewShown", 
    "move", 
    "onMinimapClicked", 
    "playSound2D", 
    "sessionProvider", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__logEntryError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getFlashName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.canChangeAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellIdFromPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, boundingBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, minimapTexture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

## Relationships

- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.move (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getImagePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getBoundingBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getFlashName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getMinimapDimensions (Runtime class dictionary)