# LSBeamTargetComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBeamTargetComponent
- **Objects:** 51
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSBeamTargetComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBeamTargetComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BeamParam", 
    "BeamRibbonComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "HierarchyComponent", 
    "LSBeamTargetComponent", 
    "LSPrefabs", 
    "Math", 
    "TYPE_CHECKING", 
    "TimeInterval", 
    "_BEAM_NAME_TO_PREFAB_KEY", 
    "_logger", 
    "absolute_import", 
    "functools", 
    "getPrefabPath", 
    "listvalues", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.BeamParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.BeamRibbonComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lifetime", 
    "prevUpdateTime", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.BeamRibbonComponent.lifetime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.BeamRibbonComponent.prevUpdateTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.BeamRibbonComponent.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### LSBeamTargetComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBeamTargetComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBeamTargetComponent.HierarchyComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "parent", 
    "reset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.HierarchyComponent.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.HierarchyComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.HierarchyComponent.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: CGF.HierarchyComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.HierarchyComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_DMG_BEAM_Y_OFFSET", 
    "_UPDATE_TICK_LENGTH", 
    "_applyEffect", 
    "_beamVisibilityUpdate", 
    "_onAvatarReady", 
    "_onDmgGameObjectLoaded", 
    "_onGameObjectLoaded", 
    "_removeDMGEffect", 
    "_safeActivate", 
    "_safeDeactivate", 
    "_safeRemove", 
    "_setBeamActive", 
    "applyEffects", 
    "onDestroy", 
    "removeEffects", 
    "showDamage"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._applyEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, beamParam, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._beamVisibilityUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._onDmgGameObjectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, beamName, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._onGameObjectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, beamName, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._removeDMGEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, beamName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._safeActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queue, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._safeDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queue, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._safeRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queue, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent._setBeamActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, isActive, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent.applyEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, beamName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent.removeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSBeamTargetComponent.showDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBeamTargetComponent.LSPrefabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BEAM_DAMAGE", 
    "BEAM_IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.TimeInterval"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.TimeInterval"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.TimeInterval"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.TimeInterval"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBeamTargetComponent.TimeInterval"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBeamTargetComponent._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSBeamTargetComponent.getPrefabPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### LSBeamTargetComponent.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LSBeamTargetComponent.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent.TimeInterval - **DECLARES_METHOD** -> LSBeamTargetComponent.TimeInterval.stop (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval - **DECLARES_METHOD** -> LSBeamTargetComponent.TimeInterval.isStarted (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval - **DECLARES_METHOD** -> LSBeamTargetComponent.TimeInterval.start (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval - **DECLARES_METHOD** -> LSBeamTargetComponent.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval - **DECLARES_METHOD** -> LSBeamTargetComponent.TimeInterval.restart (Runtime class dictionary)
- LSBeamTargetComponent - **IMPORTS** -> functools (Runtime module namespace reference)
- LSBeamTargetComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBeamTargetComponent.BeamParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBeamTargetComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._beamVisibilityUpdate (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._removeDMGEffect (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._applyEffect (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._onGameObjectLoaded (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent.applyEffects (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._safeRemove (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._safeActivate (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent.removeEffects (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._setBeamActive (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent.onDestroy (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._onDmgGameObjectLoaded (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent.showDamage (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.LSBeamTargetComponent._safeDeactivate (Runtime class dictionary)
- LSBeamTargetComponent - **IMPORTS** -> Math (Runtime module namespace reference)
- LSBeamTargetComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- LSBeamTargetComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- LSBeamTargetComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- LSBeamTargetComponent.HierarchyComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- LSBeamTargetComponent.HierarchyComponent - **DECLARES_METHOD** -> LSBeamTargetComponent.HierarchyComponent.reset (Runtime class dictionary)
- LSBeamTargetComponent.HierarchyComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.HierarchyComponent.parent (Runtime property descriptor)
- LSBeamTargetComponent.LSPrefabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- LSBeamTargetComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSBeamTargetComponent.BeamRibbonComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- LSBeamTargetComponent.BeamRibbonComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.BeamRibbonComponent.prevUpdateTime (Runtime property descriptor)
- LSBeamTargetComponent.BeamRibbonComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.BeamRibbonComponent.target (Runtime property descriptor)
- LSBeamTargetComponent.BeamRibbonComponent - **DECLARES_PROPERTY** -> LSBeamTargetComponent.BeamRibbonComponent.lifetime (Runtime property descriptor)