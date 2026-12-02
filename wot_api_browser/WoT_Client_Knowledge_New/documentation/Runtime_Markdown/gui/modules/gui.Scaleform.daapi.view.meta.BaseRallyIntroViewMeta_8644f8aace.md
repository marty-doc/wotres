# gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta
- **Objects:** 12
- **Updated:** 2026-12-02 11:02:42

## Objects

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyIntroViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseRallyIntroViewMeta", 
    "BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyIntroViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_checkCoolDowns", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_populate", 
    "_startListening", 
    "_stopListening", 
    "getCoolDownRequests", 
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._checkCoolDowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._doLeave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.getCoolDownRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView"
}

## Relationships

- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._checkCoolDowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyIntroViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView (Runtime class __bases__)