# gui.active_vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.active_vehicle
- **Objects:** 10
- **Updated:** 2026-12-02 11:03:49

## Objects

### gui.active_vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/active_vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "ActiveVehicleSeasonType", 
    "BigWorld", 
    "SeasonType", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle.ActiveVehicleSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActiveVehicleSeasonType__onSetActiveVehSeason", 
    "_ActiveVehicleSeasonType__updateServer", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.active_vehicle.ActiveVehicleSeasonType.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr, defaultSeasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.active_vehicle.SeasonType"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.active_vehicle.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.active_vehicle.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Vehicles

### gui.active_vehicle._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

## Relationships

- gui.active_vehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.active_vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.active_vehicle.ActiveVehicleSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.active_vehicle.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason (Runtime class dictionary)
- gui.active_vehicle.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer (Runtime class dictionary)
- gui.active_vehicle.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.active_vehicle.ActiveVehicleSeasonType.get (Runtime class dictionary)
- gui.active_vehicle - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.active_vehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.active_vehicle.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.active_vehicle.SeasonType - **DECLARES_METHOD** -> gui.active_vehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.active_vehicle.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)