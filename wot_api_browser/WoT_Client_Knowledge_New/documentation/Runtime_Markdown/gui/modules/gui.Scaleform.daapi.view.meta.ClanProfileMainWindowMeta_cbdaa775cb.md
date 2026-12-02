# gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:47

## Objects

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileMainWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ClanProfileMainWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setWindowTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setWindowTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setDataS (Runtime class dictionary)