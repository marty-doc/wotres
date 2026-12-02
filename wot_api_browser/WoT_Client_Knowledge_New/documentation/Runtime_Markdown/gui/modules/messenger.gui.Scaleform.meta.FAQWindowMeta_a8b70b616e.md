# messenger.gui.Scaleform.meta.FAQWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.FAQWindowMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.FAQWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "FAQWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView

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

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_appendTextS", 
    "onLinkClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.as_appendTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta"
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.onLinkClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta"
}

## Relationships

- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.onLinkClicked (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.as_appendTextS (Runtime class dictionary)