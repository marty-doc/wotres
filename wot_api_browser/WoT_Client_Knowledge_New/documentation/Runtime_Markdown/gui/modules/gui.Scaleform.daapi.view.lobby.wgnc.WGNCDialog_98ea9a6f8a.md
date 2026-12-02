# gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:37

## Objects

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCDialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "WGNCDialog", 
    "WGNCDialogMeta", 
    "absolute_import", 
    "g_wgncProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "doAction", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog"
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog"
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId, isButtonClicked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog"
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog"
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId, isButtonClicked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta.doAction (Runtime class dictionary)