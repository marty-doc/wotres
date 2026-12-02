# gui.impl.lobby.tank_setup.ammunition_panel.groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_panel.groups_controller
- **Objects:** 28
- **Updated:** 2026-12-02 11:13:19

## Objects

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "HangarAmmunitionBlocksController", 
    "HangarAmmunitionGroupsController", 
    "RANDOM_GROUPS", 
    "prbDispatcherProperty"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_autoCreating", 
    "_controller", 
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "_updateGroupModel", 
    "_vehicle", 
    "createGroupsModels", 
    "finalize", 
    "getCurrentSection", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateGroupModel", 
    "updateGroupSectionModel", 
    "updateGroupsModels", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HangarAmmunitionBlocksController__isDisabled", 
    "_updateShells", 
    "prbDispatcher", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)