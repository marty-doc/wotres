# gui.battle_control.vehicle_getter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.vehicle_getter
- **Objects:** 24
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.vehicle_getter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/vehicle_getter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AUTO_ROTATION_FLAG", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TRACK_WITHIN_TRACK_DEVICES", 
    "TankmenStatesIterator", 
    "VEHICLE_DEVICES", 
    "VEHICLE_INDICATOR_TYPE", 
    "VehicleDeviceStatesIterator", 
    "WHEELED_VEHICLE_DEVICES", 
    "_COATED_OPTICS_TAG", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "getAutoRotationFlag", 
    "getCrewMainRolesWithIndexes", 
    "getCrewMainRolesWoIndexes", 
    "getOptionalDevices", 
    "getOptionalDevicesByVehID", 
    "getVehicleIndicatorType", 
    "getYawLimits", 
    "hasTurretRotator", 
    "hasYawLimits", 
    "isCoatedOpticsInstalled", 
    "isTrackWithinTrackTech", 
    "isWheeledTech", 
    "lmap"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.AUTO_ROTATION_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IGNORE_IN_UI", 
    "TURN_OFF", 
    "TURN_ON"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.TankmenStatesIterator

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

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.battle_control.vehicle_getter.TankmenStatesIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.vehicle_getter.TankmenStatesIterator"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.battle_control.vehicle_getter.VEHICLE_INDICATOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "DEFAULT", 
    "SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter._COATED_OPTICS_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

coatedOptics

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Vehicles

### gui.battle_control.vehicle_getter.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.vehicle_getter.defaultdict"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.getAutoRotationFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.getCrewMainRolesWithIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewRoles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.battle_control.vehicle_getter.getCrewMainRolesWoIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewRoles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.battle_control.vehicle_getter.getOptionalDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.vehicle_getter.getOptionalDevicesByVehID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.vehicle_getter.getVehicleIndicatorType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.getYawLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.hasTurretRotator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.battle_control.vehicle_getter.hasYawLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.isCoatedOpticsInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.isTrackWithinTrackTech

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles, Vehicle Physics and Movement

### gui.battle_control.vehicle_getter.isWheeledTech

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.vehicle_getter.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Maps and Environment

## Relationships

- gui.battle_control.vehicle_getter.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.vehicle_getter.defaultdict - **DECLARES_METHOD** -> gui.battle_control.vehicle_getter.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.vehicle_getter.AUTO_ROTATION_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.battle_control.vehicle_getter - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.vehicle_getter.VEHICLE_INDICATOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator - **DECLARES_METHOD** -> gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.clear (Runtime class dictionary)
- gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator - **DECLARES_METHOD** -> gui.battle_control.vehicle_getter.VehicleDeviceStatesIterator.next (Runtime class dictionary)
- gui.battle_control.vehicle_getter.TankmenStatesIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.vehicle_getter.TankmenStatesIterator - **DECLARES_METHOD** -> gui.battle_control.vehicle_getter.TankmenStatesIterator.next (Runtime class dictionary)