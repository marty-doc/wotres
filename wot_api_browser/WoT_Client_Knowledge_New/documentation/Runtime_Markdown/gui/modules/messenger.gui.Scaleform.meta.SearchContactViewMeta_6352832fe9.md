# messenger.gui.Scaleform.meta.SearchContactViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.SearchContactViewMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:21:51

## Objects

### messenger.gui.Scaleform.meta.SearchContactViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/SearchContactViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "SearchContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultInitData", 
    "_getInitDataObject", 
    "_populate", 
    "onCancel"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getDefaultInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getSearchDPS", 
    "as_setSearchDisabledS", 
    "as_setSearchResultTextS", 
    "search"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_getSearchDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchDisabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchResultTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.search

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.search (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchDisabledS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_getSearchDPS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchResultTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView - **INHERITS** -> messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)