# frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta
- **Objects:** 39
- **Updated:** 2026-12-02 10:59:06

## Objects

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FrontlineMinimapMeta", 
    "MinimapComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, modeText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.onZoomModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, change)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__logEntryError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getFlashName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.canChangeAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellIdFromPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, boundingBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, minimapTexture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.delEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setMatrix (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.move (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.addEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getImagePath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.isModalViewShown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.playSound2D (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getBoundingBox (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._processMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.invoke (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugin (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.applyNewSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._createFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent._getFlashName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getCellName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)