# gui.shared.gui_items.vehicle_mechanics.mechanic_detectors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Detection and Visibility
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.mechanic_detectors
- **Objects:** 51
- **Updated:** 2026-12-02 11:16:58

## Objects

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/mechanic_detectors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "CHASSIS_MECHANICS_BITS", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ChassisTypes", 
    "ENGINE_MECHANICS_BITS", 
    "ENGINE_MECHANIC_DETECTORS", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_LOW_CHARGE_SHOT", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_MECHANICS_TO_RELOAD_TYPES", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_TWIN_GUN", 
    "LOW_CHARGE_SHOT", 
    "ModuleMechanicData", 
    "OrderedDict", 
    "SpecBoostModeMechanicVariant", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "getMechanicFromMechanicsParams", 
    "hasChassisMechanicBit", 
    "isAutoReloadGun", 
    "isAutoShootGun", 
    "isCombatThrottleEngine", 
    "isDualAccuracy", 
    "isDualGun", 
    "isHydraulicChassis", 
    "isLowChargeShotGun", 
    "isTwinGun", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ChassisTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CAN_BE_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_MECHANICS_TO_RELOAD_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.GUN_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

14

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModuleMechanicData(mask, getter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "mask"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModuleMechanicData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModuleMechanicData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.getter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.mask

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.getMechanicFromMechanicsParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicParams, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.hasChassisMechanicBit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isAutoShootGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isCombatThrottleEngine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isDualAccuracy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isDualGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isHydraulicChassis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isLowChargeShotGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.isTwinGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._make (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.mask (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._replace (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData.getter (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ModuleMechanicData._asdict (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.ChassisTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.mechanic_detectors.SpecBoostModeMechanicVariant._member_type_ (Runtime class dictionary)