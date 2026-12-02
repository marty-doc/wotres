# gui.clans.data_wrapper.stronghold_event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.data_wrapper.stronghold_event
- **Objects:** 50
- **Updated:** 2026-12-02 11:04:49

## Objects

### gui.clans.data_wrapper.stronghold_event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/data_wrapper/stronghold_event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FieldsCheckerMixin", 
    "StrongholdEventClanInfoData", 
    "StrongholdEventConfig", 
    "StrongholdEventSettingsData", 
    "_StrongholdEventClanInfoData", 
    "_StrongholdEventConfig", 
    "_StrongholdEventSettingsData", 
    "fmtUnavailableValue", 
    "makeTupleByDict", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin._getCriticalFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isFieldValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getPrimeTimeEnd", 
    "getPrimeTimeStart"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getEndDate", 
    "getStartDate", 
    "getUnfreezeVehicleRoles", 
    "getVisibleEndDate", 
    "getVisibleStartDate"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getUnfreezeVehicleRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEndDate", 
    "getEventConfig", 
    "getStartDate"
  ], 
  "bases": [
    "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_StrongholdEventClanInfoData(primetime_start, primetime_end)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "primetime_end", 
    "primetime_start"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _StrongholdEventClanInfoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _StrongholdEventClanInfoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_end

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_start

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_StrongholdEventConfig(name, vehicle_levels, primetimes, set_primetimes_roles, reset_authority_role, min_destroy_vehicle_for_victory, min_destroy_vehicle_for_defeat, visible_start_date, event_start_date, visible_end_date, event_end_date, show_top_medal, unfreeze_vehicle_roles)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "event_end_date", 
    "event_start_date", 
    "min_destroy_vehicle_for_defeat", 
    "min_destroy_vehicle_for_victory", 
    "name", 
    "primetimes", 
    "reset_authority_role", 
    "set_primetimes_roles", 
    "show_top_medal", 
    "unfreeze_vehicle_roles", 
    "vehicle_levels", 
    "visible_end_date", 
    "visible_start_date"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _StrongholdEventConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _StrongholdEventConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_end_date

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_start_date

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_defeat

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_victory

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.primetimes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.reset_authority_role

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.set_primetimes_roles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.show_top_medal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.unfreeze_vehicle_roles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.vehicle_levels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_end_date

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_start_date

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_StrongholdEventClanInfoData(event_config,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "event_config"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _StrongholdEventClanInfoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _StrongholdEventClanInfoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData.event_config

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.fmtUnavailableValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fields=(), dummy=--)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.data_wrapper.stronghold_event.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData - **INHERITS** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventSettingsData.getEventConfig (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.show_top_medal (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.primetimes (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.unfreeze_vehicle_roles (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.reset_authority_role (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_start_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.name (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_defeat (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_end_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.min_destroy_vehicle_for_victory (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.set_primetimes_roles (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.vehicle_levels (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.event_start_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig.visible_end_date (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **INHERITS** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventConfig (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getUnfreezeVehicleRoles (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleEndDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventConfig.getVisibleStartDate (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData.event_config (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventSettingsData._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData - **INHERITS** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeEnd (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event.StrongholdEventClanInfoData.getPrimeTimeStart (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_start (Runtime property descriptor)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._make (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._replace (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **DECLARES_METHOD** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData._asdict (Runtime class dictionary)
- gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData - **DECLARES_PROPERTY** -> gui.clans.data_wrapper.stronghold_event._StrongholdEventClanInfoData.primetime_end (Runtime property descriptor)