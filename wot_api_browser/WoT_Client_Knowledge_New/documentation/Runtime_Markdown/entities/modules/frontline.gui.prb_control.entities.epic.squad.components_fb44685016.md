# frontline.gui.prb_control.entities.epic.squad.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.squad.components
- **Objects:** 13
- **Updated:** 2026-12-02 10:59:17

## Objects

### frontline.gui.prb_control.entities.epic.squad.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/squad/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EpicSquadRestrictionsProvider", 
    "SquadRestrictionsProvider", 
    "absolute_import", 
    "account_helpers", 
    "getVehicleType", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAllSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider._getAllSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoreOwnVehiclesInUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider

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

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (intCDs, platoonVehicleGroupsRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicles, platoonTagRestrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoreOwnVehiclesInUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.components.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider - **INHERITS** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.EpicSquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__squadRestrictions (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__applyVehicleGroupsRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider._SquadRestrictionsProvider__getTagsWithoutSlot (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.isValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.hasSlotForVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.components.SquadRestrictionsProvider.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.components - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.components - **IMPORTS** -> account_helpers (Runtime module namespace reference)