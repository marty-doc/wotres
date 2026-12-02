# gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel
- **Objects:** 9
- **Updated:** 2026-12-02 11:01:25

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/SwitchModePanel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SwitchModePanel", 
    "SwitchModePanelMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_populate", 
    "onSelectCheckBoxAutoSquad"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SwitchModePanelMeta.SwitchModePanelMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel"
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel.onSelectCheckBoxAutoSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel"
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_setVisibleS", 
    "onSelectCheckBoxAutoSquad", 
    "switchMode"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.onSelectCheckBoxAutoSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.switchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.SwitchModePanelMeta.SwitchModePanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanel.onSelectCheckBoxAutoSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.onSelectCheckBoxAutoSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.SwitchModePanel.SwitchModePanelMeta.switchMode (Runtime class dictionary)