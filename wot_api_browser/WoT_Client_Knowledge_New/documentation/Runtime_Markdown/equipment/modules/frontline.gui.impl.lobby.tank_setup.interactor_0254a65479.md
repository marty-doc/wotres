# frontline.gui.impl.lobby.tank_setup.interactor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.tank_setup.interactor
- **Objects:** 138
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.tank_setup.interactor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseAutoRenewal", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "FrontlineConst", 
    "FrontlineInteractor", 
    "IEpicBattleMetaGameController", 
    "ReservesAutoRenewal", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "becomeNonPlayerState", 
    "dependency", 
    "showFrontlineConfirmDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_installedIndices", 
    "_playerLayout", 
    "_resetInstalledIndices", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "buyMore", 
    "changeSlotItem", 
    "getPlayerLayout", 
    "revertSlot", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetInstalledIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst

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

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor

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

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCheckboxState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getPendingPurchaseSkillIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.setCheckboxState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, User Interface

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### frontline.gui.impl.lobby.tank_setup.interactor.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.becomeNonPlayerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.showFrontlineConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### frontline.gui.impl.lobby.tank_setup.interactor.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.updateFrom (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor._createAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCurrentLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.confirm (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyQuit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.revert (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getSetupLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getInstalledLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.setCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getPendingPurchaseSkillIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getChangedList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.tabs (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getFilterType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getTabsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.filter (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.dealPanel (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlots (Runtime class dictionary)