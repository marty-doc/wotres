# frontline.gui.impl.lobby.presenters.frontline_ability_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.frontline_ability_presenter
- **Objects:** 324
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AbilitiesTemplates", 
    "AmmunitionPanelConstants", 
    "Array", 
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "BattleAbilitiesSetupModel", 
    "BattleAbilityDetails", 
    "BattleAbilityLevelModel", 
    "BattleAbilityLevelParamModel", 
    "BattleAbilityProvider", 
    "CATEGORIES_ORDER", 
    "EpicBattleTabs", 
    "EpicMetaGameSkill", 
    "FrontlineAbilityPresenter", 
    "FrontlineConst", 
    "FrontlineInteractor", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "KeyboardSetting", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "R", 
    "SkillOrderTooltip", 
    "SoundGroups", 
    "TEMPLATES", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "g_currentVehicle", 
    "getFrontlineState", 
    "getSkillParams", 
    "typing", 
    "viewitems", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "default", 
    "meters", 
    "percents", 
    "percentsBySecond", 
    "seconds", 
    "skillParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.default

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.meters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percentsBySecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.seconds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.skillParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants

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

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Resources and Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Security and Validation

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Resources and Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext.slotID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "details", 
    "getCategoriesOrder", 
    "getCategoriesOrderType", 
    "getDetailsType", 
    "getIsTypeSelected", 
    "getKeyNames", 
    "getKeyNamesType", 
    "getModeState", 
    "getPointsAmount", 
    "getSlots", 
    "getSlotsType", 
    "getTotalPurchasePrice", 
    "getVehicleType", 
    "onApplyToTypeChanged", 
    "onCurrentAbilityLevelChanged", 
    "setCategoriesOrder", 
    "setIsTypeSelected", 
    "setKeyNames", 
    "setModeState", 
    "setPointsAmount", 
    "setSlots", 
    "setTotalPurchasePrice", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.details

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getIsTypeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getPointsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getTotalPurchasePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setCategoriesOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setIsTypeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setKeyNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setPointsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setTotalPurchasePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getDescription", 
    "getIntCD", 
    "getIsActivated", 
    "getLevelInfos", 
    "getLevelInfosType", 
    "getName", 
    "getSelectedLevel", 
    "setCategory", 
    "setDescription", 
    "setIntCD", 
    "setIsActivated", 
    "setLevelInfos", 
    "setName", 
    "setSelectedLevel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIsActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfosType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIsActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setLevelInfos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getParams", 
    "getParamsType", 
    "setId", 
    "setParams"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getName", 
    "getSign", 
    "getValue", 
    "getValueTemplate", 
    "setId", 
    "setName", 
    "setSign", 
    "setValue", 
    "setValueTemplate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getSign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValueTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setSign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValueTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleAbilityProvider__epicMetaGameCtrl", 
    "_BattleAbilityProvider__sessionProvider", 
    "_fillStatus", 
    "_getCategoryRank", 
    "_getCriteria", 
    "_getEpicSkills", 
    "_getItemTypeID", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItemsList", 
    "updateArray", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCategoryRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicBattleTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ABILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "epicMetaGameCtrl", 
    "getSkillInfo", 
    "isActivated", 
    "levels", 
    "maxLvl", 
    "price", 
    "skillID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.getSkillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.isActivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_FrontlineAbilityPresenter__applyAbilitiesToTypeSettings", 
    "_FrontlineAbilityPresenter__epicController", 
    "_FrontlineAbilityPresenter__fillDetailsSkillLevels", 
    "_FrontlineAbilityPresenter__getCurrentLayoutItem", 
    "_FrontlineAbilityPresenter__itemsCache", 
    "_FrontlineAbilityPresenter__onApplyToTypeChanged", 
    "_FrontlineAbilityPresenter__onBattleAbilitiesUpdated", 
    "_FrontlineAbilityPresenter__onChangedVehicle", 
    "_FrontlineAbilityPresenter__onCurrentAbilityLevelChanged", 
    "_FrontlineAbilityPresenter__onDealCancelled", 
    "_FrontlineAbilityPresenter__onEpicUpdated", 
    "_FrontlineAbilityPresenter__onGameModeStatusChange", 
    "_FrontlineAbilityPresenter__updateDetails", 
    "_FrontlineAbilityPresenter__updateProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getEvents", 
    "_getKeySettings", 
    "_getSlotIdxByCategory", 
    "_onAdd", 
    "_onRevertItem", 
    "_onSlotSelected", 
    "_revertItem", 
    "_selectItem", 
    "_update", 
    "_updateModel", 
    "_vehicle", 
    "createSlotActions", 
    "createToolTipContent", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levels, skillData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_FrontlineInteractor__epicController", 
    "_checkboxState", 
    "_createAutoRenewal", 
    "applyAutoRenewal", 
    "applyQuit", 
    "confirm", 
    "getChangedList", 
    "getCheckboxState", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getPendingPurchaseSkillIds", 
    "getSetupLayout", 
    "revert", 
    "setCheckboxState", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCheckboxState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getPendingPurchaseSkillIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.setCheckboxState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_get", 
    "_getDefault", 
    "_set", 
    "app", 
    "getCurrentMapping", 
    "getDefaultValue", 
    "getKeyName", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.ControlSetting"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getCurrentMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.setSystemValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.SkillOrderTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TEMPLATES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_AbilitiesTemplates__templateDir", 
      "type": "_wulf.ResAccessor"
    }
  ], 
  "class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TankSetupSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Events and Handlers, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.getFrontlineState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.getSkillParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillLevelData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- frontline.gui.impl.lobby.presenters.frontline_ability_presenter - **EXPOSES_RUNTIME_INSTANCE** -> frontline.gui.frontline_helpers.AbilitiesTemplates (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onAdd (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._selectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onSlotSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getKeySettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._revertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.updateBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._vehicle (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParamsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.updateFrom (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor._createAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCurrentLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.confirm (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyQuit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.revert (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getSetupLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getInstalledLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.setCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getPendingPurchaseSkillIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getChangedList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.SkillOrderTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValueTemplate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setSign (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValueTemplate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getSign (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.filter (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.items (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.init (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCategoryRank (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.fillArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getItemTypeID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicBattleTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.seconds (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percentsBySecond (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.default (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.skillParams (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.meters (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percents (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.category (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.isActivated (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.getSkillInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIntCD (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setSelectedLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setLevelInfos (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIntCD (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIsActivated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfos (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIsActivated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfosType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getSelectedLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.invalidate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addMap (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addReal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addResource (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setBool (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addBool (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setReal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setMap (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setString (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addString (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setResource (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.transaction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.removeValues (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.remove (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array._gorg (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.reserve (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setModeState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrderType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setTotalPurchasePrice (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getModeState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getPointsAmount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setPointsAmount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNames (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setCategoriesOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getDetailsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setIsTypeSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setKeyNames (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getTotalPurchasePrice (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNamesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.details (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getIsTypeSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **INHERITS** -> account_helpers.settings_core.options.ControlSetting (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getDefaultValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.app (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._set (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._get (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getCurrentMapping (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._getDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.setSystemValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getKeyName (Runtime class dictionary)