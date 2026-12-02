# vehicle_systems.stricted_loading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.stricted_loading
- **Objects:** 13
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.stricted_loading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/stricted_loading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IS_EDITOR", 
    "_HIGH_PRIORITY", 
    "_LOG_LEAKS", 
    "_LOG_MSG", 
    "_MAX_PRIORITY", 
    "_restrictedLoadCall", 
    "_weakCall", 
    "_weakMethodCall", 
    "absolute_import", 
    "debug_utils", 
    "functools", 
    "inspect", 
    "loadingPriority", 
    "makeCallbackWeak", 
    "restrictBySpace", 
    "restrictBySpaceAndNode", 
    "weakref"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._HIGH_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

128

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._LOG_LEAKS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._LOG_MSG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Prevented possible leak of callback!

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._MAX_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

96

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._restrictedLoadCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, node, callback, resource, args, kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._weakCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackWeak, predefArgs, predefKwargs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading._weakMethodCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selfWeak, methodWeak, predefArgs, predefKwargs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading.loadingPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading.restrictBySpace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.stricted_loading.restrictBySpaceAndNode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles, XML and Game Configuration

## Relationships

- vehicle_systems.stricted_loading - **IMPORTS** -> functools (Runtime module namespace reference)
- vehicle_systems.stricted_loading - **IMPORTS** -> inspect (Runtime module namespace reference)
- vehicle_systems.stricted_loading - **IMPORTS** -> debug_utils (Runtime module namespace reference)
- vehicle_systems.stricted_loading - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicle_systems.stricted_loading - **IMPORTS** -> BigWorld (Runtime module namespace reference)