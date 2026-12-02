# helpers.fixed_dict

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.fixed_dict
- **Objects:** 49
- **Updated:** 2026-12-02 11:18:15

## Objects

### helpers.fixed_dict

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/fixed_dict.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "RoleEquipmentState", 
    "StateWithTimeInterval", 
    "StatusWithTimeInterval", 
    "TimeInterval", 
    "VisualScriptEquipmentPublicState", 
    "VisualScriptEquipmentState", 
    "absolute_import", 
    "getRoleEquipmentState", 
    "getStateWithTimeInterval", 
    "getStatusWithTimeInterval", 
    "getTimeInterval", 
    "getVisualScriptEquipmentPublicState", 
    "getVisualScriptEquipmentState", 
    "namedtuple", 
    "typing"
  ]
}

### helpers.fixed_dict.RoleEquipmentState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RoleEquipmentState(level, progress)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "progress"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.RoleEquipmentState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.RoleEquipmentState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RoleEquipmentState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.RoleEquipmentState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RoleEquipmentState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.RoleEquipmentState.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.RoleEquipmentState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.StateWithTimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TimeInterval(stateID, timeInterval, isSourceVehicle)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSourceVehicle", 
    "stateID", 
    "timeInterval"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### helpers.fixed_dict.StateWithTimeInterval._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TimeInterval object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TimeInterval object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval.isSourceVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

**Additional Topics:** Vehicles

### helpers.fixed_dict.StateWithTimeInterval.stateID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval.timeInterval

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StatusWithTimeInterval(statusID, startTime, endTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "startTime", 
    "statusID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.StatusWithTimeInterval._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StatusWithTimeInterval object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StatusWithTimeInterval object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval.statusID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TimeInterval(startTime, endTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.TimeInterval._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.TimeInterval._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TimeInterval object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.TimeInterval._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TimeInterval object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.TimeInterval.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.TimeInterval.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VisualScriptEquipmentPublicState(stage,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "stage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState"
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VisualScriptEquipmentPublicState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState"
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VisualScriptEquipmentPublicState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState"
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState.stage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState"
}

### helpers.fixed_dict.VisualScriptEquipmentState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VisualScriptEquipmentState(quantity, endTime, totalTime, prevStage, stage, locked)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "locked", 
    "prevStage", 
    "quantity", 
    "stage", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.VisualScriptEquipmentState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VisualScriptEquipmentState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VisualScriptEquipmentState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.locked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.prevStage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.quantity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.stage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.getRoleEquipmentState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.getStateWithTimeInterval

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.getStatusWithTimeInterval

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.getTimeInterval

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.getVisualScriptEquipmentPublicState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.getVisualScriptEquipmentState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.fixed_dict.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.fixed_dict.TimeInterval - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.TimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.TimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.TimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.TimeInterval.endTime (Runtime property descriptor)
- helpers.fixed_dict.TimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.TimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.TimeInterval.startTime (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentPublicState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.VisualScriptEquipmentPublicState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentPublicState._make (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentPublicState._replace (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentPublicState._asdict (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentPublicState.stage (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StateWithTimeInterval.timeInterval (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StateWithTimeInterval.stateID (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StateWithTimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StateWithTimeInterval.isSourceVehicle (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StateWithTimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.StateWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StateWithTimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StatusWithTimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StatusWithTimeInterval.statusID (Runtime property descriptor)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StatusWithTimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StatusWithTimeInterval.endTime (Runtime property descriptor)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_METHOD** -> helpers.fixed_dict.StatusWithTimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval - **DECLARES_PROPERTY** -> helpers.fixed_dict.StatusWithTimeInterval.startTime (Runtime property descriptor)
- helpers.fixed_dict - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.fixed_dict.VisualScriptEquipmentState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.totalTime (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentState._make (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.prevStage (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentState._replace (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.VisualScriptEquipmentState._asdict (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.stage (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.endTime (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.locked (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.VisualScriptEquipmentState.quantity (Runtime property descriptor)
- helpers.fixed_dict.RoleEquipmentState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.RoleEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.RoleEquipmentState.level (Runtime property descriptor)
- helpers.fixed_dict.RoleEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.RoleEquipmentState._make (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.RoleEquipmentState._replace (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState - **DECLARES_METHOD** -> helpers.fixed_dict.RoleEquipmentState._asdict (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState - **DECLARES_PROPERTY** -> helpers.fixed_dict.RoleEquipmentState.progress (Runtime property descriptor)