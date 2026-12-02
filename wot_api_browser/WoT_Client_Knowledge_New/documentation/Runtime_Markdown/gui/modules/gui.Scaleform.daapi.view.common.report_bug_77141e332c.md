# gui.Scaleform.daapi.view.common.report_bug

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.report_bug
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:55

## Objects

### gui.Scaleform.daapi.view.common.report_bug

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/report_bug.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "GUI_SETTINGS", 
    "IExternalLinksController", 
    "R", 
    "ReportBugPanel", 
    "ReportBugPanelMeta", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "makeHtmlString"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.DIALOG_BUTTON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_populate", 
    "makeHyperLink", 
    "reportBug", 
    "reportBugOpenConfirm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ReportBugPanelMeta.ReportBugPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.makeHyperLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (linkType, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBugOpenConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setHyperLinkS", 
    "reportBug"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.as_setHyperLinkS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.reportBug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta"
}

### gui.Scaleform.daapi.view.common.report_bug.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.report_bug.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.ReportBugPanelMeta.ReportBugPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.makeHyperLink (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBug (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBugOpenConfirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.as_setHyperLinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.reportBug (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.report_bug.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.report_bug - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.getURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.open (Runtime class dictionary)