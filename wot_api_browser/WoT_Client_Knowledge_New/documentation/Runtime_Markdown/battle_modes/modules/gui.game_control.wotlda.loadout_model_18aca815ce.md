# gui.game_control.wotlda.loadout_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.game_control.wotlda.loadout_model
- **Objects:** 48
- **Updated:** 2026-12-02 11:05:39

## Objects

### gui.game_control.wotlda.loadout_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/loadout_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "Any", 
    "BaseOptDeviceLoadoutModel", 
    "BaseOptDeviceLoadoutSchema", 
    "EQUIPMENT_ARCHETYPE_1", 
    "EQUIPMENT_ARCHETYPE_2", 
    "EQUIPMENT_ARCHETYPE_3", 
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "EmptyLoadoutField", 
    "EquipmentField", 
    "ExpectedArchetypes", 
    "LOADOUT_USAGE_PERCENTAGE", 
    "List", 
    "NullString", 
    "OneOfArchetypes", 
    "OptDeviceAssistType", 
    "Optional", 
    "PercentRange", 
    "PercentageField", 
    "Schema", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "VehicleIdField", 
    "VehicleLoadout", 
    "VehicleOptDeviceLoadoutsModel", 
    "VehicleOptDeviceLoadoutsSchema", 
    "_MODERNIZED_ARCHETYPES_TO_SIMPLE_DEVICES", 
    "_SIMPLE_DEVICES_TO_MODERNIZED_ARCHETYPES", 
    "absolute_import", 
    "baseOptDeviceLoadoutSchema", 
    "fields", 
    "models", 
    "utils", 
    "validate", 
    "vehicleOptDeviceLoadoutsSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDeviceTierArchetype", 
    "equipmentArchetype1", 
    "equipmentArchetype2", 
    "equipmentArchetype3", 
    "getDevices", 
    "linkedVehicleID", 
    "usagePercentage"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel.getDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EmptyLoadoutField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.UniCapList"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EmptyLoadoutField._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, skipValidation, converter, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.EmptyLoadoutField"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.EquipmentField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.game_control.wotlda.loadout_model.NullString"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.LOADOUT_USAGE_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

usage_percentage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.List"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.NullString

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.NullString._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.NullString"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.OneOfArchetypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.OneOf"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.OptDeviceAssistType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.OptDeviceAssistType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.OptDeviceAssistType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.PercentRange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.Range"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.PercentageField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Float"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.PercentageField._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.PercentageField"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Schema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Tuple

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.VehicleIdField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Integer"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.VehicleIdField._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleIdField"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.VehicleLoadout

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleLoadout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleLoadout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLoadout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleLoadout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLoadout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleLoadout.devices

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleLoadout.percentage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_determineAssistType", 
    "_parse", 
    "convertToView", 
    "gold", 
    "legend", 
    "vehicleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._determineAssistType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, linkedVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel.convertToView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wotlda.loadout_model.baseOptDeviceLoadoutSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.loadout_model.vehicleOptDeviceLoadoutsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.List - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.List._gorg (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model - **EXPOSES_RUNTIME_INSTANCE** -> gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema (Instance found in module global namespace)
- gui.game_control.wotlda.loadout_model.PercentageField - **INHERITS** -> dict2model.fields.Float (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.PercentageField - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.PercentageField._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.EquipmentField - **INHERITS** -> gui.game_control.wotlda.loadout_model.NullString (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.OptDeviceAssistType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.OptDeviceAssistType - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.OptDeviceAssistType._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model - **EXPOSES_RUNTIME_INSTANCE** -> gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema (Instance found in module global namespace)
- gui.game_control.wotlda.loadout_model.NullString - **INHERITS** -> dict2model.fields.String (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.NullString - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.NullString._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model - **IMPORTS** -> dict2model.utils (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.Schema - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.Schema.deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.Schema.serialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.Schema._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.Schema._serialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.OneOfArchetypes - **INHERITS** -> dict2model.validate.OneOf (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleIdField - **INHERITS** -> dict2model.fields.Integer (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleIdField - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleIdField._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.Tuple - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.Tuple._gorg (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._determineAssistType (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._parse (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel.convertToView (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.EmptyLoadoutField - **INHERITS** -> dict2model.fields.UniCapList (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.EmptyLoadoutField - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.EmptyLoadoutField._convert (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model.PercentRange - **INHERITS** -> dict2model.validate.Range (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleLoadout._make (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **DECLARES_PROPERTY** -> gui.game_control.wotlda.loadout_model.VehicleLoadout.devices (Runtime property descriptor)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleLoadout._replace (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wotlda.loadout_model.VehicleLoadout._asdict (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout - **DECLARES_PROPERTY** -> gui.game_control.wotlda.loadout_model.VehicleLoadout.percentage (Runtime property descriptor)