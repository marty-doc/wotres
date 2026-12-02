# gui.Scaleform.daapi.view.meta.ProfileWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ProfileWindowMeta
- **Objects:** 15
- **Updated:** 2026-12-02 11:03:05

## Objects

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ProfileWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ProfileWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_addFriendAvailableS", 
    "as_addToClanAvailableS", 
    "as_addToClanVisibleS", 
    "as_setCreateChannelAvailableS", 
    "as_setIgnoredAvailableS", 
    "as_setInitDataS", 
    "userAddFriend", 
    "userAddToClan", 
    "userCreatePrivateChannel", 
    "userSetIgnored"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addFriendAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addToClanAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addToClanVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setCreateChannelAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setIgnoredAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userAddFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userAddToClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userCreatePrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userSetIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userCreatePrivateChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userAddToClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userSetIgnored (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.userAddFriend (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addFriendAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addToClanAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setIgnoredAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_addToClanVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta.as_setCreateChannelAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)