# account_helpers.vehicle_rotation

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.vehicle_rotation
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.vehicle_rotation

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/vehicle_rotation.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "VehicleRotation", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleRotation__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation._VehicleRotation__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Client-Server Communication, Vehicles

### account_helpers.vehicle_rotation.VehicleRotation.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.VehicleRotation.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation"
}

**Additional Topics:** Client-Server Communication, Vehicles

### account_helpers.vehicle_rotation.partial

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

**Additional Topics:** Vehicles

### account_helpers.vehicle_rotation.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

## Relationships

- account_helpers.vehicle_rotation - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.vehicle_rotation.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.vehicle_rotation.VehicleRotation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation._VehicleRotation__onGetCacheResponse (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation.setAccount (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation.synchronize (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation - **DECLARES_METHOD** -> account_helpers.vehicle_rotation.VehicleRotation.getCache (Runtime class dictionary)