# frontline.gui.frontline_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.frontline_helpers
- **Objects:** 122
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.frontline_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/frontline_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AbilitiesTemplates", 
    "BigWorld", 
    "CommandMapping", 
    "FINISH_REASON", 
    "FLBattleTypeDescription", 
    "FrontlineState", 
    "IEpicBattleMetaGameController", 
    "List", 
    "PrimeTimeStatus", 
    "R", 
    "RESERVES_MODIFIER_NAMES", 
    "TEMPLATES", 
    "absolute_import", 
    "backport", 
    "becomeNonPlayerState", 
    "chain", 
    "createEpicParam", 
    "defaultdict", 
    "dependency", 
    "getFrontlineState", 
    "getHotKeyInfoListByIndex", 
    "getHotKeyListCommands", 
    "getHotKeysInfo", 
    "getReserveIconPath", 
    "getSkillParams", 
    "getStatesUnavailableForHangar", 
    "i18n", 
    "isAnnouncedCycleState", 
    "isFinishedCycleState", 
    "isHangarAvailable", 
    "makeNewEpicBattleFinishResultLabel", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates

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

### frontline.gui.frontline_helpers.AbilitiesTemplates.default

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates.meters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates.percents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates.percentsBySecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates.seconds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.AbilitiesTemplates.skillParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_helpers.FINISH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (descriptionType, reservesModifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=, sizeFolder=c_136x136)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, File System and Packages, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription.getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FLBattleTypeDescription.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FLBattleTypeDescription"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.FrontlineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.FrontlineState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.FrontlineState"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController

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

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### frontline.gui.frontline_helpers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### frontline.gui.frontline_helpers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.List"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.R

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

### frontline.gui.frontline_helpers.TEMPLATES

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

### frontline.gui.frontline_helpers.becomeNonPlayerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.chain"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.chain"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.createEpicParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (curLvlEq, tooltipIdentifier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### frontline.gui.frontline_helpers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.frontline_helpers.defaultdict"
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.getFrontlineState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.getHotKeyInfoListByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.frontline_helpers.getHotKeyListCommands

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.frontline_helpers.getHotKeysInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### frontline.gui.frontline_helpers.getReserveIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### frontline.gui.frontline_helpers.getSkillParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillLevelData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### frontline.gui.frontline_helpers.getStatesUnavailableForHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.frontline_helpers.isAnnouncedCycleState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frontlineState=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.isFinishedCycleState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frontlineState=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.isHangarAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.frontline_helpers.makeNewEpicBattleFinishResultLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.frontline_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.frontline_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frontline.gui.frontline_helpers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- frontline.gui.frontline_helpers.defaultdict - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.defaultdict.copy (Runtime class dictionary)
- frontline.gui.frontline_helpers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_helpers.chain - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.chain.from_iterable (Runtime class dictionary)
- frontline.gui.frontline_helpers.chain - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.chain.next (Runtime class dictionary)
- frontline.gui.frontline_helpers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- frontline.gui.frontline_helpers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- frontline.gui.frontline_helpers.List - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.List._gorg (Runtime class dictionary)
- frontline.gui.frontline_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- frontline.gui.frontline_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.frontline_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.frontline_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- frontline.gui.frontline_helpers - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- frontline.gui.frontline_helpers.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.seconds (Runtime property descriptor)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.percentsBySecond (Runtime property descriptor)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.default (Runtime property descriptor)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.skillParams (Runtime property descriptor)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.meters (Runtime property descriptor)
- frontline.gui.frontline_helpers.AbilitiesTemplates - **DECLARES_PROPERTY** -> frontline.gui.frontline_helpers.AbilitiesTemplates.percents (Runtime property descriptor)
- frontline.gui.frontline_helpers - **EXPOSES_RUNTIME_INSTANCE** -> frontline.gui.frontline_helpers.AbilitiesTemplates (Instance found in module global namespace)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- frontline.gui.frontline_helpers.FLBattleTypeDescription - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- frontline.gui.frontline_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- frontline.gui.frontline_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.frontline_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.frontline_helpers.FrontlineState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_helpers.FrontlineState - **DECLARES_METHOD** -> frontline.gui.frontline_helpers.FrontlineState._member_type_ (Runtime class dictionary)
- frontline.gui.frontline_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)