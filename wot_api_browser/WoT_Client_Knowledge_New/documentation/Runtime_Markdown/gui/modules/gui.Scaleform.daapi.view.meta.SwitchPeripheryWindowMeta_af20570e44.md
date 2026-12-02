# gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta
- **Objects:** 13
- **Updated:** 2026-12-02 11:03:13

## Objects

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SwitchPeripheryWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SimpleWindowMeta", 
    "SwitchPeripheryWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setButtonsS", 
    "as_setImageS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setButtonsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonsList, align, btnWidth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setImageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgPath, imgBottomMargin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, descrition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setWindowTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.onBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getServersDPS", 
    "as_setSelectedIndexS", 
    "as_setServerParamsS", 
    "onDropDownOpened", 
    "requestForChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_getServersDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_setSelectedIndexS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_setServerParamsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, showDropDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.onDropDownOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.requestForChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_setSelectedIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.requestForChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.as_setServerParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta.onDropDownOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setImageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SimpleWindowMeta.onBtnClick (Runtime class dictionary)