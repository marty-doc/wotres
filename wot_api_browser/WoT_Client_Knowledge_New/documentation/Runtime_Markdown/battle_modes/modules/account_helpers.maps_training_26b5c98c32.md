# account_helpers.maps_training

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/account_helpers.maps_training
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.maps_training

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/maps_training.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountCommands", 
    "DEFAULT_PROGRESS_VALUE", 
    "Event", 
    "MAX_SCENARIO_PROGRESS", 
    "MT_PDATA_KEY", 
    "MapsTraining", 
    "VEHICLE_TYPE", 
    "absolute_import", 
    "extractScenarioProgress", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.DEFAULT_PROGRESS_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### account_helpers.maps_training.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### account_helpers.maps_training.MAX_SCENARIO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MT_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mapsTraining

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapsTraining__getResult", 
    "_MapsTraining__onGetCacheResponse", 
    "getCache", 
    "getGeometryData", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining._MapsTraining__getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, vehType, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.maps_training.MapsTraining.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining.getGeometryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.MapsTraining.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.maps_training.VEHICLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### account_helpers.maps_training.extractScenarioProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, team, veh_type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.partial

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

**Additional Topics:** Equipment and Consumables

### account_helpers.maps_training.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- account_helpers.maps_training.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training.MapsTraining - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.setAccount (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.synchronize (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.getGeometryData (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining.getCache (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining - **DECLARES_METHOD** -> account_helpers.maps_training.MapsTraining._MapsTraining__getResult (Runtime class dictionary)
- account_helpers.maps_training - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.maps_training.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- account_helpers.maps_training.Event - **DECLARES_METHOD** -> account_helpers.maps_training.Event.clear (Runtime class dictionary)