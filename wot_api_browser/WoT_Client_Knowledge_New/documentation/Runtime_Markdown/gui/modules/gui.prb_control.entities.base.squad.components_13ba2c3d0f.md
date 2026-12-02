# gui.prb_control.entities.base.squad.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.components
- **Objects:** 20
- **Updated:** 2026-12-02 11:15:12

## Objects

### gui.prb_control.entities.base.squad.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MAX_VEHICLE_LEVEL", 
    "SquadRestrictionsProvider", 
    "_countVehiclesByCompDescr", 
    "_countVehiclesByTagAndLevel", 
    "_getVehicleInfo", 
    "_totalVehNumberByLevels", 
    "absolute_import", 
    "account_helpers", 
    "defaultdict", 
    "getVehicleType", 
    "typing", 
    "viewitems", 
    "viewkeys"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SquadRestrictionsProvider__applyVehicleGroupsRestrictions", 
    "_SquadRestrictionsProvider__getTagsWithoutSlot", 
    "_SquadRestrictionsProvider__squadRestrictions", 
    "_getAllSelectedVehicles", 
    "_unitEntity", 
    "fini", 
    "hasSlotForVehicle", 
    "init", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (intCDs, platoonVehicleGroupsRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicles, platoonTagRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoreOwnVehiclesInUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components._countVehiclesByCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components._countVehiclesByTagAndLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicles, tagsToCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components._getVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, tagsToGet)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components._totalVehNumberByLevels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (countedVehiclesByLevels, levels)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.defaultdict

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.components.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.prb_control.entities.base.squad.components.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.prb_control.entities.base.squad.components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.prb_control.entities.base.squad.components.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.prb_control.entities.base.squad.components.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.prb_control.entities.base.squad.components.defaultdict - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.defaultdict.copy (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.components - **IMPORTS** -> typing (Runtime module namespace reference)