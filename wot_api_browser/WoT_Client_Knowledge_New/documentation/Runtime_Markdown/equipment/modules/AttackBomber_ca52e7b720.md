# AttackBomber

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AttackBomber
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:36

## Objects

### AttackBomber

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AttackBomber.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AreaOfEffect", 
    "AttackBomber", 
    "BigWorld", 
    "Math", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "division", 
    "math", 
    "vehicles"
  ]
}

### AttackBomber.AreaOfEffect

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

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### AttackBomber.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Resources and Configuration, XML and Game Configuration

### AttackBomber.AreaOfEffect._adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### AttackBomber.AreaOfEffect._areaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### AttackBomber.AreaOfEffect._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._isAreaVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._isAttackerEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._isMarkersManagerReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### AttackBomber.AreaOfEffect._onMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### AttackBomber.AreaOfEffect._showArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### AttackBomber.AreaOfEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AreaOfEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AreaOfEffect"
}

**Additional Topics:** Visual Effects

### AttackBomber.AttackBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LINE_WIDTH", 
    "SKIP_FLAGS", 
    "STRIKE_LINES", 
    "_carpetBombing", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect"
  ]
}

### AttackBomber.AttackBomber._carpetBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.AttackBomber.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.AttackBomber.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling

## Relationships

- AttackBomber - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- AttackBomber.AreaOfEffect - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AttackBomber.AreaOfEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_PROPERTY** -> AttackBomber.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_PROPERTY** -> AttackBomber.AreaOfEffect._direction (Runtime property descriptor)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._showArea (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_PROPERTY** -> AttackBomber.AreaOfEffect.areaColor (Runtime property descriptor)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_PROPERTY** -> AttackBomber.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._showMarker (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AttackBomber.AreaOfEffect - **DECLARES_METHOD** -> AttackBomber.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AttackBomber - **IMPORTS** -> math (Runtime module namespace reference)
- AttackBomber - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AttackBomber - **IMPORTS** -> Math (Runtime module namespace reference)
- AttackBomber.AttackBomber - **INHERITS** -> AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- AttackBomber.AttackBomber - **DECLARES_METHOD** -> AttackBomber.AttackBomber._carpetBombing (Runtime class dictionary)
- AttackBomber.AttackBomber - **DECLARES_METHOD** -> AttackBomber.AttackBomber.onEnterWorld (Runtime class dictionary)
- AttackBomber.AttackBomber - **DECLARES_METHOD** -> AttackBomber.AttackBomber.onLeaveWorld (Runtime class dictionary)