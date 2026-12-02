# frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller
- **Objects:** 87
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_hangar_ammunition_groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FLHangarAmmunitionGroupsController", 
    "FRONTLINE_GROUPS", 
    "HangarAmmunitionGroupsController", 
    "IEpicBattleMetaGameController", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FLHangarAmmunitionGroupsController__epicMetaGameCtrl", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Matchmaker and Matchmaking

## Relationships

- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.FLHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.fl_hangar_ammunition_groups_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)