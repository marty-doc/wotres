# gui.Scaleform.daapi.view.lobby.rally.BaseRallyView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rally.BaseRallyView
- **Objects:** 31
- **Updated:** 2026-12-02 11:01:47

## Objects

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseRallyView", 
    "BaseRallyViewMeta", 
    "EVENT_BUS_SCOPE", 
    "IGlobalListener", 
    "LOG_DEBUG", 
    "LeavePrbAction", 
    "MethodsRules", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "getPrbRequestCoolDown"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._checkCoolDowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._doLeave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.getCoolDownRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setCoolDownS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta.as_setCoolDownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, requestId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.getPrbRequestCoolDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rqTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta.as_setCoolDownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._checkCoolDowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delayable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isDelayerProcessed (Runtime class dictionary)