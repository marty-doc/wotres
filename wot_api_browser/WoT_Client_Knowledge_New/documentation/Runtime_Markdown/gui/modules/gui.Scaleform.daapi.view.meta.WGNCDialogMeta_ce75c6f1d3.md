# gui.Scaleform.daapi.view.meta.WGNCDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.WGNCDialogMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:20

## Objects

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/WGNCDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SimpleDialogMeta", 
    "WGNCDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setButtonEnablingS", 
    "as_setButtonFocusS", 
    "as_setButtonsS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonEnablingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonFocusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta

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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId, isButtonClicked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)