# gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time
- **Objects:** 163
- **Updated:** 2026-12-02 11:01:18

## Objects

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Configs", 
    "EpicBattleServerPresenter", 
    "EpicBattlesPrimeTimeView", 
    "EpicPrimeTimeMeta", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "ServerListItemPresenter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "showHangar", 
    "text_styles", 
    "time_formatters", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildTooltip", 
    "_getEndOfCycleTooltipText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._getEndOfCycleTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_EpicBattlesPrimeTimeView__epicController", 
    "_EpicBattlesPrimeTimeView__lobbyContext", 
    "_dispose", 
    "_getController", 
    "_getCycleFinishedOnThisServerText", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getStatusText", 
    "_getTimeText", 
    "_isAlertBGVisible", 
    "_onServerSettingsChange", 
    "_populate", 
    "_serverPresenterClass", 
    "_setBackground", 
    "_setCloseBtnVisibility", 
    "_setFullscreenModeSupported", 
    "_setHeaderText", 
    "_setShadowVisibility"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getCycleFinishedOnThisServerText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleNumber, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbForcedActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._isAlertBGVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._serverPresenterClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setCloseBtnVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setFullscreenModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setShadowVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setCloseBtnVisibilityS", 
    "as_setFullscreenModeSupportedS", 
    "as_setHeaderTextS", 
    "as_setShadowVisibilityS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setBackgroundSourceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSupported)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setHeaderTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setShadowVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.R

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.deltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPeripheryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.invalidatePingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.statusDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setHeaderTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setShadowVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **INHERITS** -> gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setShadowVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getCycleFinishedOnThisServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._serverPresenterClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setFullscreenModeSupported (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setCloseBtnVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._getEndOfCycleTooltipText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)