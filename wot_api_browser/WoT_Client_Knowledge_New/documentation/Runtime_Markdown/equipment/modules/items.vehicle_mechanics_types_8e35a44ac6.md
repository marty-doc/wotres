# items.vehicle_mechanics_types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.vehicle_mechanics_types
- **Objects:** 17
- **Updated:** 2026-12-02 11:20:20

## Objects

### items.vehicle_mechanics_types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/vehicle_mechanics_types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL_VEHICLE_MECHANIC_KEYS", 
    "Enum", 
    "MECHANIC_KEY_BY_NAME", 
    "SpecBoostModeMechanicVariant", 
    "VEHICLE_MECHANIC_VALUES", 
    "VehicleMechanic", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "VehicleMechanicVariant", 
    "_MECHANIC_VARIANT_TYPES_BY_MECHANIC", 
    "_MECHANIC_VARIANT_VALUES_BY_MECHANIC", 
    "_xml", 
    "absolute_import", 
    "getVehicleMechanicKey", 
    "readMechanicVariant", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.Enum"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.Enum"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.SpecBoostModeMechanicVariant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMBAT_THROTTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicVariant", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicle_mechanics_types.SpecBoostModeMechanicVariant._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.SpecBoostModeMechanicVariant"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### items.vehicle_mechanics_types.VehicleMechanic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "SPEC_BOOST_MODE", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "find"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanic._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanic"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanic.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanic"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanicKey"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanicVariant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.VehicleMechanicVariant.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.vehicle_mechanics_types.VehicleMechanicVariant"
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.getVehicleMechanicKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, mechanicParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.readMechanicVariant

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.vehicle_mechanics_types.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- items.vehicle_mechanics_types.VehicleMechanic - **INHERITS** -> enum.Enum (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanic - **DECLARES_METHOD** -> items.vehicle_mechanics_types.VehicleMechanic.find (Runtime class dictionary)
- items.vehicle_mechanics_types.VehicleMechanic - **DECLARES_METHOD** -> items.vehicle_mechanics_types.VehicleMechanic._member_type_ (Runtime class dictionary)
- items.vehicle_mechanics_types.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanicKey - **DECLARES_PROPERTY** -> items.vehicle_mechanics_types.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- items.vehicle_mechanics_types.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.Enum - **DECLARES_METHOD** -> items.vehicle_mechanics_types.Enum._member_type_ (Runtime class dictionary)
- items.vehicle_mechanics_types.Enum - **DECLARES_METHOD** -> items.vehicle_mechanics_types.Enum._convert (Runtime class dictionary)
- items.vehicle_mechanics_types - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.vehicle_mechanics_types.VehicleMechanicVariant - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.vehicle_mechanics_types.VehicleMechanicVariant - **DECLARES_METHOD** -> items.vehicle_mechanics_types.VehicleMechanicVariant.fromString (Runtime class dictionary)
- items.vehicle_mechanics_types - **IMPORTS** -> typing (Runtime module namespace reference)
- items.vehicle_mechanics_types.SpecBoostModeMechanicVariant - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- items.vehicle_mechanics_types.SpecBoostModeMechanicVariant - **INHERITS** -> enum.Enum (Runtime class __bases__)
- items.vehicle_mechanics_types.SpecBoostModeMechanicVariant - **DECLARES_METHOD** -> items.vehicle_mechanics_types.SpecBoostModeMechanicVariant._member_type_ (Runtime class dictionary)