# gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:02:47

## Objects

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ClanPersonalInvitesWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ClanPersonalInvitesWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setActualInvitesTextS", 
    "as_showWaitingAnimationS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_setActualInvitesTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_showWaitingAnimationS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_showWaitingAnimationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_setActualInvitesTextS (Runtime class dictionary)