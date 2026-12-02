# last_stand.gui.impl.lobby.hangar_ammunition_panel_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.hangar_ammunition_panel_view
- **Objects:** 141
- **Updated:** 2026-12-02 11:20:51

## Objects

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "AmmunitionGroupsController", 
    "AmmunitionItemsSection", 
    "AmmunitionPanelConstants", 
    "AmmunitionShellsSection", 
    "BaseAmmunitionBlocksController", 
    "BattleBoostersBlock", 
    "ConsumablesBlock", 
    "GroupData", 
    "IGuiLoader", 
    "LSAmmunitionBlocksController", 
    "LSConsumablesBlock", 
    "LSHangarAmmunitionGroupsController", 
    "LSShellsBlock", 
    "LSTankSetupConstants", 
    "LS_GROUPS", 
    "LS_GROUPS_ALTERNATIVE", 
    "OptDeviceBlock", 
    "ShellsBlock", 
    "TankSetupConstants", 
    "_CMD_KEYS_123", 
    "_CMD_KEYS_456", 
    "_PRESET_AMMO_SECTIONS", 
    "_PRESET_MAP_AMMO_KEYS", 
    "absolute_import", 
    "cycle", 
    "dependency", 
    "getLSConsumables", 
    "getSettings", 
    "setSettings", 
    "tabUpdateFunc"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmoPanelSwitchPreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.createGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupSectionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setNewItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getInstalledCount", 
    "getIsWarning", 
    "getMaxCount", 
    "setInstalledCount", 
    "setIsWarning", 
    "setMaxCount"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getInstalledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getIsWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setInstalledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setIsWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.addSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.sections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleBoosters", 
    "_updateLSConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateBattleBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateLSConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateOptDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_getPreset", 
    "_guiLoader", 
    "_setPreset", 
    "finalize", 
    "setNextPreset"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.setNextPreset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock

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
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSTankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlot", 
    "_updateEmptySlot", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "_updateSpecializations", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateEmptySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSpecializations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._ShellsBlock__isAmmoNotFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants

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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

cycle(iterable) --> cycle object

Return elements from the iterable until it is exhausted.
Then repeat the sequence indefinitely.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.setSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateShells (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateLSConsumables (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._createViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getSectionsByGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.addSections (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController._getTabs (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.updateBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.groupID (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.sections (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.setNextPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._setPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getNewItemsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlotsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setNewItemsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmoPanelSwitchPreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setIsWarning (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setInstalledCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getIsWarning (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getMaxCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setMaxCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getInstalledCount (Runtime class dictionary)