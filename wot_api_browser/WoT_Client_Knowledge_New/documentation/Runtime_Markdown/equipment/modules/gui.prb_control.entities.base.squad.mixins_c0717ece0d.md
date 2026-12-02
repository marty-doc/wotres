# gui.prb_control.entities.base.squad.mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.mixins
- **Objects:** 18
- **Updated:** 2026-12-02 11:15:13

## Objects

### gui.prb_control.entities.base.squad.mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/mixins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SquadRestrictionsMixin", 
    "SquadRestrictionsProvider"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isSquadRestrictionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (intCDs, platoonVehicleGroupsRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicles, platoonTagRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._getAllSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoreOwnVehiclesInUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsProvider.fini (Runtime class dictionary)