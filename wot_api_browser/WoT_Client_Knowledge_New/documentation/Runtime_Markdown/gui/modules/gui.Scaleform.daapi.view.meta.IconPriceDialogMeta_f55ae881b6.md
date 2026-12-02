# gui.Scaleform.daapi.view.meta.IconPriceDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.IconPriceDialogMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:55

## Objects

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/IconPriceDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "IconDialog", 
    "IconPriceDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMessagePriceS", 
    "as_setOperationAllowedS", 
    "as_setPriceLabelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
  ]
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setMessagePriceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setOperationAllowedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setPriceLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setPriceLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setMessagePriceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setOperationAllowedS (Runtime class dictionary)