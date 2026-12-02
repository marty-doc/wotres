# gui.impl.common.ammunition_panel.ammunition_groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.ammunition_panel.ammunition_groups_controller
- **Objects:** 53
- **Updated:** 2026-12-02 11:06:09

## Objects

### gui.impl.common.ammunition_panel.ammunition_groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "AmmunitionGroupsController", 
    "AmmunitionItemsGroup", 
    "AmmunitionPanelConstants", 
    "GROUPS_MAP", 
    "GroupData", 
    "RANDOM_GROUPS", 
    "SWITCHABLE_SECTIONS", 
    "SetupStates", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleAbilities", 
    "_updateBattleBoosters", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleAbilities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateOptDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.createGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentIndex", 
    "getGroupId", 
    "getSections", 
    "getSectionsType", 
    "getSetupSelectorType", 
    "getTotalCount", 
    "setCurrentIndex", 
    "setGroupId", 
    "setSections", 
    "setTotalCount", 
    "setupSelector"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getCurrentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSectionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSetupSelectorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setCurrentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setupSelector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GroupData(groupID, sections)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "sections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.sections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "NORMAL", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_groups_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setupSelector (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSections (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setCurrentIndex (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getGroupId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setGroupId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getTotalCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSetupSelectorType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setTotalCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getCurrentIndex (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSectionsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setSections (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._make (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.groupID (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._replace (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._asdict (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.sections (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates._member_type_ (Runtime class dictionary)