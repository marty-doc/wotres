# account_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_shared
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/account_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AmmoIterator", 
    "CustomizationType", 
    "FairplayViolationType", 
    "FairplayViolations", 
    "ITEM_TYPES", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LayoutIterator", 
    "NotificationItem", 
    "SoftException", 
    "Tuple", 
    "Union", 
    "_VERSION_REGEXP", 
    "absolute_import", 
    "collections", 
    "currentWeekPlayDaysCount", 
    "getAmmoDiff", 
    "getClientMainVersion", 
    "getCustomizationItem", 
    "getEquipmentsDiff", 
    "getFairPlayViolationName", 
    "getViolationsByMask", 
    "isValidClientVersion", 
    "parseVersion", 
    "re", 
    "readClientServerVersion", 
    "time", 
    "total_ordering", 
    "validateCustomizationItem", 
    "vehicles"
  ]
}

### account_shared.AmmoIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.AmmoIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.AmmoIterator"
}

### account_shared.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### account_shared.FairplayViolationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### account_shared.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_shared.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.LayoutIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.LayoutIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.LayoutIterator"
}

### account_shared.NotificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NotificationItem__compare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### account_shared.NotificationItem._NotificationItem__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.NotificationItem"
}

**Additional Topics:** Social Features and Communication

### account_shared.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### account_shared.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### account_shared.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_shared.Tuple"
}

### account_shared.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.currentWeekPlayDaysCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (curTime, newDayStart, newWeekStart)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.getAmmoDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ammo1, ammo2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.getClientMainVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_shared.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custType, custID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### account_shared.getEquipmentsDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eqs1, eqs2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.getFairPlayViolationName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.getViolationsByMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.isValidClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_shared.parseVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (version)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.readClientServerVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_shared.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_shared.validateCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Security and Validation

## Relationships

- account_shared.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- account_shared.Tuple - **DECLARES_METHOD** -> account_shared.Tuple._gorg (Runtime class dictionary)
- account_shared.FairplayViolationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared.LayoutIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared.LayoutIterator - **DECLARES_METHOD** -> account_shared.LayoutIterator.next (Runtime class dictionary)
- account_shared.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- account_shared.AmmoIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared.AmmoIterator - **DECLARES_METHOD** -> account_shared.AmmoIterator.next (Runtime class dictionary)
- account_shared.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared - **IMPORTS** -> re (Runtime module namespace reference)
- account_shared - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- account_shared - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- account_shared - **IMPORTS** -> time (Runtime module namespace reference)
- account_shared.NotificationItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared.NotificationItem - **DECLARES_METHOD** -> account_shared.NotificationItem._NotificationItem__compare (Runtime class dictionary)
- account_shared - **IMPORTS** -> collections (Runtime module namespace reference)
- account_shared.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_shared.FairplayViolations - **DECLARES_METHOD** -> account_shared.FairplayViolations.getViolationsByType (Runtime class dictionary)
- account_shared.FairplayViolations - **DECLARES_METHOD** -> account_shared.FairplayViolations.setViolationType (Runtime class dictionary)
- account_shared.FairplayViolations - **DECLARES_METHOD** -> account_shared.FairplayViolations.getViolationType (Runtime class dictionary)