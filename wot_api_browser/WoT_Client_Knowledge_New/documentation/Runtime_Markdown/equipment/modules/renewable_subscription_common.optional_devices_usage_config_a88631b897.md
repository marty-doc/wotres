# renewable_subscription_common.optional_devices_usage_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/renewable_subscription_common.optional_devices_usage_config
- **Objects:** 30
- **Updated:** 2026-12-02 11:22:33

## Objects

### renewable_subscription_common.optional_devices_usage_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/renewable_subscription_common/optional_devices_usage_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "Enum", 
    "GENERIC_OPTIONAL_DEVICE_MAP_TO_EQUIPMENT_NAME", 
    "GenericOptionalDevice", 
    "OptionalDevicesUsageConst", 
    "SoftException", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_getVehicleTypeCompDescr", 
    "_logger", 
    "_parseDevicesLoadouts", 
    "_readOptionalDevicesUsage", 
    "_validateOverrideConfig", 
    "absolute_import", 
    "convertServerDiffToRichTypes", 
    "lmap", 
    "logging", 
    "namedtuple", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.Enum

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

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.Enum"
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.Enum"
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice"
}

### renewable_subscription_common.optional_devices_usage_config.OptionalDevicesUsageConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COPY", 
    "REMOVE", 
    "UPDATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.optional_devices_usage_config.SoftException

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLevelClassRoleGroup(level, vehClass, role)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "role", 
    "vehClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.role

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.vehClass

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLoadout(devices, percentage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLoadout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLoadout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.devices

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.percentage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.optional_devices_usage_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config._getVehicleTypeCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### renewable_subscription_common.optional_devices_usage_config._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config._parseDevicesLoadouts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config._readOptionalDevicesUsage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### renewable_subscription_common.optional_devices_usage_config._validateOverrideConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (configDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### renewable_subscription_common.optional_devices_usage_config.convertServerDiffToRichTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (configDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.lmap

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

**Additional Topics:** Client-Server Communication, Maps and Environment, Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### renewable_subscription_common.optional_devices_usage_config.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- renewable_subscription_common.optional_devices_usage_config - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> renewable_subscription_common.optional_devices_usage_config.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config - **IMPORTS** -> logging (Runtime module namespace reference)
- renewable_subscription_common.optional_devices_usage_config.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.Enum - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.Enum._member_type_ (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.Enum - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.Enum._convert (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice - **INHERITS** -> enum.Enum (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.GenericOptionalDevice._member_type_ (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- renewable_subscription_common.optional_devices_usage_config.OptionalDevicesUsageConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config - **IMPORTS** -> typing (Runtime module namespace reference)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._make (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **DECLARES_PROPERTY** -> renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.devices (Runtime property descriptor)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._replace (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **DECLARES_METHOD** -> renewable_subscription_common.optional_devices_usage_config.VehicleLoadout._asdict (Runtime class dictionary)
- renewable_subscription_common.optional_devices_usage_config.VehicleLoadout - **DECLARES_PROPERTY** -> renewable_subscription_common.optional_devices_usage_config.VehicleLoadout.percentage (Runtime property descriptor)