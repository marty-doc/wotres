# gui.impl.lobby.maps_training.maps_training_tactical_maps_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_tactical_maps_config
- **Objects:** 35
- **Updated:** 2026-12-02 11:12:35

## Objects

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_tactical_maps_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MapConfig", 
    "Point", 
    "ResMgr", 
    "Scenario", 
    "TacticalMapsConfig", 
    "TacticalMapsConfigReader", 
    "Team", 
    "VEHICLE_CLASSES_ORDER", 
    "_BASE_OFFSET", 
    "_POINT_OFFSET", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MapConfig(teams, scenarios)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "scenarios", 
    "teams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MapConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MapConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.scenarios

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.teams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Point(id, textKeys, position, tooltipImage, isLeft)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "isLeft", 
    "position", 
    "textKeys", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Point object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Point object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.textKeys

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.tooltipImage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Scenario(team, vehicleType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "team", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Scenario object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Scenario object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.team

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.vehicleType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMapConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig.getMapConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "readXml"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader.readXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Team(position, tooltipImage, isLeft, scenarioPoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isLeft", 
    "position", 
    "scenarioPoints", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Team object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Team object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.scenarioPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.tooltipImage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader.readXml (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.vehicleType (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.team (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.id (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.textKeys (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.teams (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.scenarios (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.scenarioPoints (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig.getMapConfig (Runtime class dictionary)