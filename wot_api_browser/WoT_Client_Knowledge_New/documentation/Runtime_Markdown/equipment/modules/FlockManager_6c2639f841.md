# FlockManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/FlockManager
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:51

## Objects

### FlockManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/FlockManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "FlockManager", 
    "Math", 
    "_FLOCK_ENABLED", 
    "absolute_import", 
    "g_FlockManager", 
    "getManager"
  ]
}

### FlockManager.FlockManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FlockManager__onTrigger", 
    "_FlockManager__onVehicleEnter", 
    "_FlockManager__onVehicleLeave", 
    "addFlock", 
    "onProjectile", 
    "onSpaceLoaded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlockManager.FlockManager._FlockManager__onTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flockId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager._FlockManager__onVehicleEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

**Additional Topics:** Vehicles

### FlockManager.FlockManager._FlockManager__onVehicleLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

**Additional Topics:** Vehicles

### FlockManager.FlockManager.addFlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, radius, explosionRadius, respawnTime, flock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.onProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

**Additional Topics:** Ballistics and Shells

### FlockManager.FlockManager.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager._FLOCK_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### FlockManager.g_FlockManager

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### FlockManager.getManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- FlockManager.FlockManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager.addFlock (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager._FlockManager__onVehicleLeave (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager._FlockManager__onVehicleEnter (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager.stop (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager.start (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager._FlockManager__onTrigger (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager.onProjectile (Runtime class dictionary)
- FlockManager.FlockManager - **DECLARES_METHOD** -> FlockManager.FlockManager.onSpaceLoaded (Runtime class dictionary)
- FlockManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- FlockManager - **IMPORTS** -> Math (Runtime module namespace reference)