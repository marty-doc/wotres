# frontline.gui.impl.lobby.progression_screen_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.progression_screen_view
- **Objects:** 186
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.progression_screen_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/progression_screen_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "EPIC_SOUND", 
    "EventBannerState", 
    "IEpicBattleMetaGameController", 
    "IGlobalListener", 
    "ProgressionScreenModel", 
    "ProgressionScreenView", 
    "R", 
    "SoundGroups", 
    "TiersSectionModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getFrontlineState", 
    "getReceivedRewardTokens", 
    "packBonusModelAndTooltipData", 
    "setReceivedRewardTokens", 
    "showEpicRewardsSelectionWindow", 
    "showFrontlineAwards", 
    "showHangar"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.EventBannerState"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getAmountRewardsToClaim", 
    "getAreRewardsJustEarned", 
    "getCountdownSeconds", 
    "getCurrentPoints", 
    "getFrontlineState", 
    "getIsMaxLevel", 
    "getLevel", 
    "getNeededPoints", 
    "getTiersSections", 
    "getTiersSectionsType", 
    "onClaimRewards", 
    "onClose", 
    "setAmountRewardsToClaim", 
    "setAreRewardsJustEarned", 
    "setCountdownSeconds", 
    "setCurrentPoints", 
    "setFrontlineState", 
    "setIsMaxLevel", 
    "setLevel", 
    "setNeededPoints", 
    "setTiersSections"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAmountRewardsToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAreRewardsJustEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCountdownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getFrontlineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getIsMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getNeededPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSectionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAmountRewardsToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAreRewardsJustEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCountdownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setFrontlineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setIsMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setNeededPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setTiersSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionScreenView__checkHasNewRewards", 
    "_ProgressionScreenView__epicController", 
    "_ProgressionScreenView__frontlineLevel", 
    "_ProgressionScreenView__frontlineProgress", 
    "_ProgressionScreenView__isMaxLevel", 
    "_ProgressionScreenView__levelUpXp", 
    "_ProgressionScreenView__newRewardsCount", 
    "_ProgressionScreenView__onClaimRewards", 
    "_ProgressionScreenView__onClose", 
    "_ProgressionScreenView__onEpicUpdated", 
    "_ProgressionScreenView__onGameModeStatusChange", 
    "_ProgressionScreenView__rewardsSelectionWindow", 
    "_ProgressionScreenView__tooltipItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_fillTiersSection", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateFrontlineState", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__isMaxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__levelUpXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__newRewardsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClaimRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onEpicUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

**Additional Topics:** Battle Modes and Scenarios

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillTiersSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._updateFrontlineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.R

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

**Additional Topics:** XML and Game Configuration

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getEnd", 
    "getRewards", 
    "getRewardsType", 
    "getStart", 
    "setEnd", 
    "setRewards", 
    "setStart"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewFlags"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.getFrontlineState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.getReceivedRewardTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.setReceivedRewardTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokens)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.progression_screen_view.showEpicRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onRewardsReceivedCallback=, onCloseCallback=, onLoadedCallback=, isAutoDestroyWindowsOnReceivedRewards=True, level=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.showFrontlineAwards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.impl.lobby.progression_screen_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewFlags - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setEnd (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getStart (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setStart (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getEnd (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewardsType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSectionsType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getIsMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCountdownSeconds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAreRewardsJustEarned (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSections (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setTiersSections (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getNeededPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAmountRewardsToClaim (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCurrentPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCountdownSeconds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setNeededPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setIsMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCurrentPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAmountRewardsToClaim (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAreRewardsJustEarned (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.EventBannerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.EventBannerState._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClaimRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillTiersSection (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__isMaxLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._updateFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineProgress (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__levelUpXp (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__newRewardsCount (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards (Runtime class dictionary)