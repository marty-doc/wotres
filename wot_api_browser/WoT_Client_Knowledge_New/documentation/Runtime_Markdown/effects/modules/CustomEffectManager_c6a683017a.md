# CustomEffectManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/CustomEffectManager
- **Objects:** 37
- **Updated:** 2026-12-02 10:56:49

## Objects

### CustomEffectManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CustomEffectManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CustomEffectManager", 
    "CustomEffectManagerSystem", 
    "EffectSettings", 
    "IS_EDITOR", 
    "Math", 
    "PixieCache", 
    "TankNodeNames", 
    "_ENABLE_PIXIE_TRACKER", 
    "_ENABLE_VALUE_TRACKER", 
    "_ENABLE_VALUE_TRACKER_ENGINE", 
    "_VEHICLE_DIRECTION_THRESHOLD", 
    "absolute_import", 
    "getCorrectedMatKinds", 
    "isVehicleAttached", 
    "material_kinds", 
    "registerComponent", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, XML and Game Configuration

### CustomEffectManager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement, XML and Game Configuration

### CustomEffectManager.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### CustomEffectManager.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### CustomEffectManager.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### CustomEffectManager.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### CustomEffectManager.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.CustomEffectManagerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### CustomEffectManager.CustomEffectManagerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.CustomEffectManagerSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### CustomEffectManager.EffectSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### CustomEffectManager.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.PixieCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "decref", 
    "getPixie", 
    "incref", 
    "onPixieLoaded", 
    "pixieCache", 
    "pixiesCount", 
    "refCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.PixieCache.decref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.PixieCache"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.PixieCache.getPixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.PixieCache"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.PixieCache.incref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.PixieCache"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.PixieCache.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBG)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CustomEffectManager.PixieCache"
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### CustomEffectManager._ENABLE_PIXIE_TRACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### CustomEffectManager._ENABLE_VALUE_TRACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### CustomEffectManager._ENABLE_VALUE_TRACKER_ENGINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### CustomEffectManager._VEHICLE_DIRECTION_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### CustomEffectManager.getCorrectedMatKinds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (terrainMatKind, waterSensor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CustomEffectManager.isVehicleAttached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### CustomEffectManager.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- CustomEffectManager.CustomEffectManagerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- CustomEffectManager.CustomEffectManagerSystem - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManagerSystem.update (Runtime class dictionary)
- CustomEffectManager.EffectSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffectManager.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffectManager - **IMPORTS** -> CGF (Runtime module namespace reference)
- CustomEffectManager - **IMPORTS** -> Math (Runtime module namespace reference)
- CustomEffectManager.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffectManager.CustomEffectManager - **DECLARES_PROPERTY** -> CustomEffectManager.CustomEffectManager.variables (Runtime property descriptor)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.enable (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.enableSelectors (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.setWheelsData (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.setVehicle (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.disableSelectors (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.update (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.deactivate (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.getParameter (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.onGearUp (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.remapNode (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.destroy (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.activate (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager - **DECLARES_METHOD** -> CustomEffectManager.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- CustomEffectManager - **IMPORTS** -> weakref (Runtime module namespace reference)
- CustomEffectManager - **IMPORTS** -> typing (Runtime module namespace reference)
- CustomEffectManager - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- CustomEffectManager.PixieCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CustomEffectManager.PixieCache - **DECLARES_METHOD** -> CustomEffectManager.PixieCache.getPixie (Runtime class dictionary)
- CustomEffectManager.PixieCache - **DECLARES_METHOD** -> CustomEffectManager.PixieCache.incref (Runtime class dictionary)
- CustomEffectManager.PixieCache - **DECLARES_METHOD** -> CustomEffectManager.PixieCache.decref (Runtime class dictionary)
- CustomEffectManager.PixieCache - **DECLARES_METHOD** -> CustomEffectManager.PixieCache.onPixieLoaded (Runtime class dictionary)
- CustomEffectManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)