# frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:06

## Objects

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineDeploymentMapMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FrontlineDeploymentMapMeta", 
    "FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setMapDimensionsS"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, modeText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.onZoomModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, change)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)