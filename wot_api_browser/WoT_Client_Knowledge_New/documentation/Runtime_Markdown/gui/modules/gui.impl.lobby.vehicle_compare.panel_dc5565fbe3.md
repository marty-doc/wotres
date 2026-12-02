# gui.impl.lobby.vehicle_compare.panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.panel
- **Objects:** 104
- **Updated:** 2026-12-02 11:14:03

## Objects

### gui.impl.lobby.vehicle_compare.panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "AmmunitionItemsSection", 
    "AmmunitionPanelConstants", 
    "BaseAmmunitionBlocksController", 
    "BaseAmmunitionPanel", 
    "CompareAmmunitionBlocksController", 
    "CompareAmmunitionGroupsController", 
    "CompareAmmunitionPanel", 
    "CompareBattleBoostersBlock", 
    "CompareCamouflageBlock", 
    "CompareConsumablesBlock", 
    "CompareOptDeviceBlock", 
    "CompareShellsBlock", 
    "GroupData", 
    "TankSetupConstants", 
    "_COMPARE_GROUPS", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController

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

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.createGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupSectionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getNewItemsCount", 
    "getSlots", 
    "getSlotsType", 
    "getType", 
    "getVehicle", 
    "getVehicleType", 
    "setName", 
    "setNewItemsCount", 
    "setSlots", 
    "setType", 
    "setVehicle", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ctx", 
    "_currentSection", 
    "_getTabs", 
    "_sections", 
    "_vehicle", 
    "addSections", 
    "getCurrentSection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateVehicle"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.addSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_controller", 
    "_createAmmunitionGroupsController", 
    "_ctx", 
    "_updateSwitchingProgress", 
    "_vehicle", 
    "changeSelectedSection", 
    "finalize", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "isNewSetupLayoutIndexValid", 
    "onLoading", 
    "update", 
    "updateSection", 
    "updateSectionsWithKeySettings", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._updateSwitchingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.changeSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection, selectedSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleBoosters", 
    "_updateCamouflage", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateBattleBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateCamouflage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateOptDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._createSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getKeySettings", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_updateSlotWithItem", 
    "_updateSpecializations"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSpecializations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CompareShellsBlock__itemsCache", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.GroupData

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.GroupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.GroupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.GroupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.GroupData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.panel.GroupData.sections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.panel.TankSetupConstants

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

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.TankSetupConstants"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.panel.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.addSections (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController._getTabs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateCamouflage (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._createSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.GroupData._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.panel.GroupData.groupID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.GroupData._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.GroupData._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.panel.GroupData.sections (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._updateSlotWithItem (Runtime class dictionary)