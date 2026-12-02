# LSBuffLaserSightComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffLaserSightComponent
- **Objects:** 30
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffLaserSightComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffLaserSightComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CollisionFlags", 
    "DynamicScriptComponent", 
    "FloatParam", 
    "LSBuffLaserSightComponent", 
    "Math", 
    "StrParam", 
    "_logger", 
    "absolute_import", 
    "groupComponent", 
    "isRendererPipelineDeferred", 
    "logging", 
    "makeCallbackWeak", 
    "old_div"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.CallbackDelayer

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

### LSBuffLaserSightComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### LSBuffLaserSightComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.CollisionFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent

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

### LSBuffLaserSightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.FloatParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.LSBuffLaserSightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_RATE", 
    "_onAvatarReady", 
    "_onLoaded", 
    "_updateLaserPoint", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._updateLaserPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.LSBuffLaserSightComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.StrParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent._logger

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

### LSBuffLaserSightComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.isRendererPipelineDeferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Equipment and Consumables, User Interface

### LSBuffLaserSightComponent.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### LSBuffLaserSightComponent.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LSBuffLaserSightComponent.LSBuffLaserSightComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.LSBuffLaserSightComponent.onDestroy (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.LSBuffLaserSightComponent._updateLaserPoint (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.LSBuffLaserSightComponent._onLoaded (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.LSBuffLaserSightComponent._onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffLaserSightComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CollisionFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffLaserSightComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffLaserSightComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffLaserSightComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffLaserSightComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffLaserSightComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffLaserSightComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffLaserSightComponent.StrParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffLaserSightComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- LSBuffLaserSightComponent.FloatParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffLaserSightComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSBuffLaserSightComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- LSBuffLaserSightComponent - **IMPORTS** -> Math (Runtime module namespace reference)