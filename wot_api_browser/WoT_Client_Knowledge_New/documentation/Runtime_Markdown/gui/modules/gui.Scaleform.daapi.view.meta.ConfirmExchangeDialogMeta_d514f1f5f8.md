# gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:02:48

## Objects

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmExchangeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setExchangeValuesS", 
    "as_updateS", 
    "exchange", 
    "onSelectedAmountChanged", 
    "openDiscountInfoPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_setExchangeValuesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldValue, needItemsValue, discountsAmountApplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.onSelectedAmountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldValue, needItemsValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.openDiscountInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.openDiscountInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.onSelectedAmountChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_setExchangeValuesS (Runtime class dictionary)