# LSBuffEffectsListPlayerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/LSBuffEffectsListPlayerComponent
- **Objects:** 52
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffEffectsListPlayerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffEffectsListPlayerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CallbackDelayer", 
    "EffectsListPlayer", 
    "LSBuffEffectComponentCommon", 
    "LSBuffEffectsListPlayerComponent", 
    "ListParam", 
    "ObjParam", 
    "ResMgr", 
    "StrParam", 
    "_START_EFFECTS_DELAY", 
    "absolute_import", 
    "effectsFromSection", 
    "groupComponent", 
    "partial"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSBuffEffectsListPlayerComponent.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_LSBuffEffectComponentCommon__checkSniperModeAvailable", 
    "_LSBuffEffectComponentCommon__onCameraChanged", 
    "_SNIPER_MODES", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_isActive", 
    "_isInSniperMode", 
    "_isVehicleObservedByAvatar", 
    "_isVisible", 
    "_needsListenToSniperMode", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onSniperModeChanged", 
    "_updateEffectsStatus", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._activateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._componentConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._deactivateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isInSniperMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._needsListenToSniperMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibleTo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._updateEffectsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSBuffEffectsListPlayerComponent__activateEffectsDelayed", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_onSniperModeChanged", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._LSBuffEffectsListPlayerComponent__activateEffectsDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsToStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._activateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._componentConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._deactivateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.ListParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.ListParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.ListParam"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.ObjParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.ObjParam.Obj

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.ObjParam"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.ObjParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffEffectsListPlayerComponent.ObjParam"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.StrParam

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent._START_EFFECTS_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffEffectsListPlayerComponent.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### LSBuffEffectsListPlayerComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffEffectsListPlayerComponent.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- LSBuffEffectsListPlayerComponent.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._componentConfigs (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isActive (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._activateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon.onDestroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVisible (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.StrParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **INHERITS** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._componentConfigs (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent.onDestroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._LSBuffEffectsListPlayerComponent__activateEffectsDelayed (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._activateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._deactivateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.reattachTo (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.play (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.clear (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.stop (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.effectsList (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.keyOff (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer - **DECLARES_PROPERTY** -> LSBuffEffectsListPlayerComponent.EffectsListPlayer.isPlaying (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.ListParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.ListParam - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.ListParam._read (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.ObjParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.ObjParam - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.ObjParam.Obj (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.ObjParam - **DECLARES_METHOD** -> LSBuffEffectsListPlayerComponent.ObjParam._read (Runtime class dictionary)