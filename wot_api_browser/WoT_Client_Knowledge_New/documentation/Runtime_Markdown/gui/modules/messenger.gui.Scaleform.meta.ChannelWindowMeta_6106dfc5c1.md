# messenger.gui.Scaleform.meta.ChannelWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.ChannelWindowMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.ChannelWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/ChannelWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView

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

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setCloseEnabledS", 
    "as_setTitleS", 
    "showFAQWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setCloseEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

## Relationships

- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setTitleS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setCloseEnabledS (Runtime class dictionary)