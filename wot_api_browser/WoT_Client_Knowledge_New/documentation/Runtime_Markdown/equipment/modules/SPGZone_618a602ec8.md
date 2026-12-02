# SPGZone

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SPGZone
- **Objects:** 24
- **Updated:** 2026-12-02 10:57:04

## Objects

### SPGZone

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SPGZone.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AreaOfEffect", 
    "BigWorld", 
    "Math", 
    "SPGZone", 
    "TriggersManager", 
    "absolute_import", 
    "math"
  ]
}

**Additional Topics:** Maps and Environment

### SPGZone.AreaOfEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment, Resources and Configuration, XML and Game Configuration

### SPGZone.AreaOfEffect._adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment, Timers and Scheduling

### SPGZone.AreaOfEffect._areaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._isAreaVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._isAttackerEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._isMarkersManagerReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### SPGZone.AreaOfEffect._onMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### SPGZone.AreaOfEffect._showArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### SPGZone.AreaOfEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.AreaOfEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### SPGZone.SPGZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TRIGGER_DIRECTION_AXIS", 
    "_TRIGGER_EXIT_INTERVAL", 
    "_TRIGGER_NAME_TEMPLATE", 
    "_TRIGGER_SCALE", 
    "_removeHitPrediction", 
    "_showMarker", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect", 
    "TriggersManager.ITriggerListener"
  ]
}

**Additional Topics:** Maps and Environment

### SPGZone.SPGZone._removeHitPrediction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Maps and Environment

### SPGZone.SPGZone._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Battle Interface and HUD, Maps and Environment

### SPGZone.SPGZone.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Maps and Environment

### SPGZone.SPGZone.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Maps and Environment

### SPGZone.SPGZone.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Maps and Environment

### SPGZone.SPGZone.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SPGZone.SPGZone"
}

**Additional Topics:** Maps and Environment

## Relationships

- SPGZone.SPGZone - **INHERITS** -> AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- SPGZone.SPGZone - **INHERITS** -> TriggersManager.ITriggerListener (Runtime class __bases__)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone.onEnterWorld (Runtime class dictionary)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone.onTriggerActivated (Runtime class dictionary)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone.onTriggerDeactivated (Runtime class dictionary)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone._showMarker (Runtime class dictionary)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone.onLeaveWorld (Runtime class dictionary)
- SPGZone.SPGZone - **DECLARES_METHOD** -> SPGZone.SPGZone._removeHitPrediction (Runtime class dictionary)
- SPGZone.AreaOfEffect - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- SPGZone.AreaOfEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_PROPERTY** -> SPGZone.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._areaDestroy (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_PROPERTY** -> SPGZone.AreaOfEffect._direction (Runtime property descriptor)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._showArea (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_PROPERTY** -> SPGZone.AreaOfEffect.areaColor (Runtime property descriptor)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_PROPERTY** -> SPGZone.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._showMarker (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- SPGZone.AreaOfEffect - **DECLARES_METHOD** -> SPGZone.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- SPGZone - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- SPGZone - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- SPGZone - **IMPORTS** -> Math (Runtime module namespace reference)
- SPGZone - **IMPORTS** -> math (Runtime module namespace reference)