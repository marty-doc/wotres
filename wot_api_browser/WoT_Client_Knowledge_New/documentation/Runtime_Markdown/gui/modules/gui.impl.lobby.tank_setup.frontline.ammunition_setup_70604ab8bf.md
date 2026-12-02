# gui.impl.lobby.tank_setup.frontline.ammunition_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.frontline.ammunition_setup
- **Objects:** 93
- **Updated:** 2026-12-02 11:13:30

## Objects

### gui.impl.lobby.tank_setup.frontline.ammunition_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FrontlineAmmunitionSetupView", 
    "HangarAmmunitionSetupView", 
    "IEpicBattleMetaGameController", 
    "R", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FrontlineAmmunitionSetupView__epicController", 
    "_FrontlineAmmunitionSetupView__onEpicUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionSetupView__getTankSetupBuilder", 
    "_HangarAmmunitionSetupView__onWotPlusDataChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_initialize", 
    "_wotPlusController"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabledVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createMainTankSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.tank_setup.frontline.ammunition_setup.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.frontline.ammunition_setup - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.FrontlineAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.HangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_setup.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)