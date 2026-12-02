# gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:02:41

## Objects

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/AbstractRallyWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractRallyWindowMeta", 
    "AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_enableWndCloseBtnS", 
    "as_loadViewS", 
    "canGoBack", 
    "onBrowseRallies", 
    "onCreateRally", 
    "onJoinRally"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_enableWndCloseBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_loadViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashAlias, pyAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.canGoBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onBrowseRallies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onCreateRally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onJoinRally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rallyId, slotIndex, peripheryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView"
}

## Relationships

- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.canGoBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_loadViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onBrowseRallies (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_enableWndCloseBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onCreateRally (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onJoinRally (Runtime class dictionary)