# helpers.tips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.tips
- **Objects:** 290
- **Updated:** 2026-12-02 11:18:21

## Objects

### helpers.tips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/tips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 90, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AccountSettings", 
    "BattleRoyaleTipsCriteria", 
    "CURRENT_REALM", 
    "ExactTipsCriteria", 
    "IBattleRoyaleController", 
    "IRankedBattlesController", 
    "IS_DEVELOPMENT", 
    "IVehiclePostProgressionController", 
    "R", 
    "ROYALE_SQUAD_TIP_SHOWN_FOR_SEASON", 
    "TipData", 
    "TipsCriteria", 
    "WATCHED_PRE_BATTLE_TIPS_SECTION", 
    "_ArenaGuiTypeValidator", 
    "_BATTLE_ROYALE_TIPS_PATTERN", 
    "_BattleLoadingTip", 
    "_BattleLoadingTipPriority", 
    "_BattlePassValidator", 
    "_BattlesValidator", 
    "_ChassisTypeValidator", 
    "_DEV_MAPS_PATTERN", 
    "_DevMapsTipsCriteria", 
    "_EPIC_BATTLE_TIPS_PATTERN", 
    "_EPIC_RANDOM_TIPS_PATTERN", 
    "_EpicBattleTipsCriteria", 
    "_EpicRandomTipsCriteria", 
    "_EventTipsCriteria", 
    "_LevelValidator", 
    "_MAPBOX_TIPS_PATTERN", 
    "_MapboxTipsCriteria", 
    "_MechanicsValidator", 
    "_NationValidator", 
    "_PostProgressionValidator", 
    "_PrecedingBattleLoadingTip", 
    "_RANDOM_TIPS_PATTERN", 
    "_RANKED_BATTLES_TIPS_PATTERN", 
    "_RandomTipsCriteria", 
    "_RankedBattlesValidator", 
    "_RankedTipsCriteria", 
    "_RealmsValidator", 
    "_ST_PATRICK_PATTERN", 
    "_TagsValidator", 
    "_TipsValidator", 
    "_VehPropertyValidator", 
    "_VehicleClassValidator", 
    "_WINBACK_TIPS_PATTERN", 
    "_WinbackTipsCriteria", 
    "_battleRoyaleTips", 
    "_buildBattleLoadingTip", 
    "_devMapsTips", 
    "_epicBattleTips", 
    "_epicRandomTips", 
    "_getRandomTipsCriteria", 
    "_getTipIconRes", 
    "_getTipWatchedCounter", 
    "_getWatchedCache", 
    "_increaseTipWatchedCounter", 
    "_logger", 
    "_mapboxTips", 
    "_randomTips", 
    "_rankedTips", 
    "_stPatrickTips", 
    "_tipsConfig", 
    "_watchedTipsCache", 
    "_winbackTips", 
    "absolute_import", 
    "collectBattleTipsCriteria", 
    "dependency", 
    "getPreBattleTipsConfig", 
    "getTipsCriteria", 
    "isBattlePassActiveSeason", 
    "lfilter", 
    "logging", 
    "namedtuple", 
    "nations", 
    "random", 
    "re", 
    "readTips", 
    "registerBattleTipCriteria", 
    "registerBattleTipsCriteria", 
    "replaceHyphenToUnderscore", 
    "showExactTip", 
    "typing"
  ]
}

### helpers.tips.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### helpers.tips.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.tips.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### helpers.tips.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### helpers.tips.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.tips.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### helpers.tips.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### helpers.tips.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### helpers.tips.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.tips.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### helpers.tips.BattleRoyaleTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleTipsCriteria__battleRoyaleController", 
    "_BattleRoyaleTipsCriteria__getSquadTip", 
    "_BattleRoyaleTipsCriteria__getTipIcon", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getSquadTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getTipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.BattleRoyaleTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.BattleRoyaleTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.BattleRoyaleTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips.ExactTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_exactTip", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips.ExactTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.ExactTipsCriteria"
}

### helpers.tips.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### helpers.tips.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Missions and Objectives

### helpers.tips.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components

### helpers.tips.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### helpers.tips.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Vehicles

### helpers.tips.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Missions and Objectives

### helpers.tips.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Hangar and Garage

### helpers.tips.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components

### helpers.tips.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### helpers.tips.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Hangar and Garage

### helpers.tips.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### helpers.tips.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### helpers.tips.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### helpers.tips.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Missions and Objectives

### helpers.tips.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Missions and Objectives

### helpers.tips.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### helpers.tips.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### helpers.tips.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Missions and Objectives

### helpers.tips.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### helpers.tips.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Store and Purchases

### helpers.tips.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### helpers.tips.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Missions and Objectives

### helpers.tips.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### helpers.tips.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### helpers.tips.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### helpers.tips.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Vehicles

### helpers.tips.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Store and Purchases

### helpers.tips.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### helpers.tips.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Vehicles

### helpers.tips.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### helpers.tips.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Progression and Economy, Vehicles

### helpers.tips.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### helpers.tips.ROYALE_SQUAD_TIP_SHOWN_FOR_SEASON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ROYALE_SQUAD_TIP_SHOWN_FOR_SEASON

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips.TipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isValid"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTipData"
  ]
}

### helpers.tips.TipData.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipData"
}

### helpers.tips.TipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ctx", 
    "_findRandomTip", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "_getTipsValidator", 
    "_suitableTipPredicate", 
    "_tipsValidator", 
    "find", 
    "setContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips.TipsCriteria._findRandomTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips.TipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._getTipsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._suitableTipPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria.setContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips.TipsCriteria"
}

**Additional Topics:** Localization and Text

### helpers.tips.WATCHED_PRE_BATTLE_TIPS_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

watchedPreBattleTipsSection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### helpers.tips._ArenaGuiTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._ArenaGuiTypeValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._ArenaGuiTypeValidator"
}

**Additional Topics:** Battle Logic, Security and Validation

### helpers.tips._BATTLE_ROYALE_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(battleRoyale\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_descriptionResId", 
    "_iconResId", 
    "_statusResId", 
    "_tipFilter", 
    "_tipId", 
    "build", 
    "getData", 
    "getPriority", 
    "getTipId", 
    "markWatched", 
    "tipFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipID, descriptionResID, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.getTipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.markWatched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTip.tipFilter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.tips._BattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._BattleLoadingTipPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GENERIC", 
    "PRECEDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._BattlePassValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isActiveSeason", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._BattlePassValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipFilter, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattlePassValidator"
}

**Additional Topics:** Battle Logic, Security and Validation

### helpers.tips._BattlesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._BattlesValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._BattlesValidator"
}

**Additional Topics:** Battle Logic, Security and Validation

### helpers.tips._ChassisTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### helpers.tips._ChassisTypeValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._ChassisTypeValidator"
}

**Additional Topics:** Security and Validation, Vehicle Physics and Movement

### helpers.tips._DEV_MAPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(devMaps\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._DevMapsTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._DevMapsTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._DevMapsTipsCriteria"
}

### helpers.tips._EPIC_BATTLE_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(epicTip\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic

### helpers.tips._EPIC_RANDOM_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(epicRandom\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._EpicBattleTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._EpicBattleTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._EpicBattleTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._EpicBattleTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._EpicRandomTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._EpicRandomTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._EpicRandomTipsCriteria"
}

### helpers.tips._EventTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

**Additional Topics:** Events and Handlers

### helpers.tips._EventTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._EventTipsCriteria"
}

**Additional Topics:** Events and Handlers

### helpers.tips._LevelValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._LevelValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._LevelValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._MAPBOX_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(mapbox\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._MapboxTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._MapboxTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._MapboxTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._MapboxTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._MapboxTipsCriteria"
}

### helpers.tips._MechanicsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._MechanicsValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._MechanicsValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._NationValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._NationValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._NationValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._PostProgressionValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isPostProgressionEnabled", 
    "_postProgressionCtrl", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### helpers.tips._PostProgressionValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipFilter, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._PostProgressionValidator"
}

**Additional Topics:** Progression and Economy, Security and Validation

### helpers.tips._PrecedingBattleLoadingTip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_showLimit", 
    "_watchedTimes", 
    "getPriority", 
    "markWatched", 
    "setShowLimit"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTip"
  ]
}

**Additional Topics:** Battle Logic

### helpers.tips._PrecedingBattleLoadingTip.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._PrecedingBattleLoadingTip.markWatched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._PrecedingBattleLoadingTip.setShowLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

**Additional Topics:** Battle Logic

### helpers.tips._RANDOM_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(tip\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._RANKED_BATTLES_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(ranked\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### helpers.tips._RandomTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._RandomTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._RandomTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._RandomTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._RandomTipsCriteria"
}

### helpers.tips._RankedBattlesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_isLeaderboardEnabled", 
    "_isShopEnabled", 
    "_isYearRewardEnabled", 
    "_rankedController", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios

### helpers.tips._RankedBattlesValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipFilter, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._RankedBattlesValidator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Security and Validation

### helpers.tips._RankedTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.tips._RankedTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._RankedTipsCriteria"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.tips._RealmsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._RealmsValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._RealmsValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._ST_PATRICK_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(stPatrick\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._TagsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._TagsValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._TagsValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._TipsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "validateRegularTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._TipsValidator.validateRegularTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._TipsValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._VehPropertyValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._VehPropertyValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._VehPropertyValidator"
}

**Additional Topics:** Security and Validation

### helpers.tips._VehicleClassValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### helpers.tips._VehicleClassValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tipFilter, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._VehicleClassValidator"
}

**Additional Topics:** Security and Validation, Vehicles

### helpers.tips._WINBACK_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(winback\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.tips._WinbackTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._WinbackTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._WinbackTipsCriteria"
}

**Additional Topics:** Battle Logic

### helpers.tips._WinbackTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.tips._WinbackTipsCriteria"
}

### helpers.tips._buildBattleLoadingTip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID, descriptionResID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### helpers.tips._getRandomTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips._getTipIconRes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID, group)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips._getTipWatchedCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### helpers.tips._getWatchedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips._increaseTipWatchedCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tipID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### helpers.tips._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### helpers.tips._watchedTipsCache

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### helpers.tips.collectBattleTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### helpers.tips.getPreBattleTipsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Resources and Configuration

### helpers.tips.getTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips.isBattlePassActiveSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### helpers.tips.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips.readTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips.registerBattleTipCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, criteriaCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### helpers.tips.registerBattleTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiTypes, criteriaCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### helpers.tips.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.tips.showExactTip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exactTipID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.tips._BattlesValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._BattlesValidator - **DECLARES_METHOD** -> helpers.tips._BattlesValidator.validate (Runtime class dictionary)
- helpers.tips.TipData - **INHERITS** -> helpers.tips._BattleLoadingTipData (Runtime class __bases__)
- helpers.tips.TipData - **DECLARES_METHOD** -> helpers.tips.TipData.isValid (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip - **INHERITS** -> helpers.tips._BattleLoadingTip (Runtime class __bases__)
- helpers.tips._PrecedingBattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._PrecedingBattleLoadingTip.markWatched (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._PrecedingBattleLoadingTip.getPriority (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._PrecedingBattleLoadingTip.setShowLimit (Runtime class dictionary)
- helpers.tips - **IMPORTS** -> random (Runtime module namespace reference)
- helpers.tips._TagsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._TagsValidator - **DECLARES_METHOD** -> helpers.tips._TagsValidator.validate (Runtime class dictionary)
- helpers.tips._DevMapsTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._DevMapsTipsCriteria - **DECLARES_METHOD** -> helpers.tips._DevMapsTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._TipsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._TipsValidator - **DECLARES_METHOD** -> helpers.tips._TipsValidator.validateRegularTip (Runtime class dictionary)
- helpers.tips._ChassisTypeValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._ChassisTypeValidator - **DECLARES_METHOD** -> helpers.tips._ChassisTypeValidator.validate (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips.BattleRoyaleTipsCriteria - **DECLARES_METHOD** -> helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getTipIcon (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria - **DECLARES_METHOD** -> helpers.tips.BattleRoyaleTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria - **DECLARES_METHOD** -> helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getSquadTip (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria - **DECLARES_METHOD** -> helpers.tips.BattleRoyaleTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria - **DECLARES_METHOD** -> helpers.tips.BattleRoyaleTipsCriteria.find (Runtime class dictionary)
- helpers.tips._EpicRandomTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EpicRandomTipsCriteria - **DECLARES_METHOD** -> helpers.tips._EpicRandomTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._VehicleClassValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._VehicleClassValidator - **DECLARES_METHOD** -> helpers.tips._VehicleClassValidator.validate (Runtime class dictionary)
- helpers.tips._MapboxTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._MapboxTipsCriteria - **DECLARES_METHOD** -> helpers.tips._MapboxTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._MapboxTipsCriteria - **DECLARES_METHOD** -> helpers.tips._MapboxTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._BattleLoadingTip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._BattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._BattleLoadingTip.markWatched (Runtime class dictionary)
- helpers.tips._BattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._BattleLoadingTip.getPriority (Runtime class dictionary)
- helpers.tips._BattleLoadingTip - **DECLARES_PROPERTY** -> helpers.tips._BattleLoadingTip.tipFilter (Runtime property descriptor)
- helpers.tips._BattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._BattleLoadingTip.build (Runtime class dictionary)
- helpers.tips._BattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._BattleLoadingTip.getData (Runtime class dictionary)
- helpers.tips._BattleLoadingTip - **DECLARES_METHOD** -> helpers.tips._BattleLoadingTip.getTipId (Runtime class dictionary)
- helpers.tips._RealmsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._RealmsValidator - **DECLARES_METHOD** -> helpers.tips._RealmsValidator.validate (Runtime class dictionary)
- helpers.tips - **IMPORTS** -> re (Runtime module namespace reference)
- helpers.tips._NationValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._NationValidator - **DECLARES_METHOD** -> helpers.tips._NationValidator.validate (Runtime class dictionary)
- helpers.tips._RankedBattlesValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._RankedBattlesValidator - **DECLARES_METHOD** -> helpers.tips._RankedBattlesValidator.validate (Runtime class dictionary)
- helpers.tips - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.tips._EventTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EventTipsCriteria - **DECLARES_METHOD** -> helpers.tips._EventTipsCriteria.find (Runtime class dictionary)
- helpers.tips._LevelValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._LevelValidator - **DECLARES_METHOD** -> helpers.tips._LevelValidator.validate (Runtime class dictionary)
- helpers.tips._VehPropertyValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._VehPropertyValidator - **DECLARES_METHOD** -> helpers.tips._VehPropertyValidator.validate (Runtime class dictionary)
- helpers.tips._BattleLoadingTipPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._ArenaGuiTypeValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._ArenaGuiTypeValidator - **DECLARES_METHOD** -> helpers.tips._ArenaGuiTypeValidator.validate (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.fightClick (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getQuests (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_PROPERTY** -> helpers.tips.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getModeState (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isActive (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController - **DECLARES_METHOD** -> helpers.tips.IBattleRoyaleController.getStats (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController - **DECLARES_METHOD** -> helpers.tips.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- helpers.tips._BattlePassValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._BattlePassValidator - **DECLARES_METHOD** -> helpers.tips._BattlePassValidator.validate (Runtime class dictionary)
- helpers.tips - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.tips.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientShields (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getCompensation (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isYearGap (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getDivisions (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.runQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isUnset (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getDivision (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- helpers.tips.IRankedBattlesController - **DECLARES_METHOD** -> helpers.tips.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips._PostProgressionValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._PostProgressionValidator - **DECLARES_METHOD** -> helpers.tips._PostProgressionValidator.validate (Runtime class dictionary)
- helpers.tips._RandomTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._RandomTipsCriteria - **DECLARES_METHOD** -> helpers.tips._RandomTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._RandomTipsCriteria - **DECLARES_METHOD** -> helpers.tips._RandomTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips.TipsCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- helpers.tips.TipsCriteria - **DECLARES_METHOD** -> helpers.tips.TipsCriteria.find (Runtime class dictionary)
- helpers.tips.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getNotifications (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getFilterDefault (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setManualData (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getNotificationDefault (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setUIFlag (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getFilterDefaults (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._getValue (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.completeVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setCounters (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getFavorites (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.clearCache (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getCounters (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setNotifications (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._readSection (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getNewbieHints (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setNewbieHints (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._readUserSection (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.isCleanPC (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getBattleHints (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getUIFlag (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getFilter (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.rebindKey (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.convert (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setFavorites (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getSettingsDefault (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setBattleHints (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setFilter (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getManualData (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings._setValue (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.onSettingsChanging (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.clearVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings - **DECLARES_METHOD** -> helpers.tips.AccountSettings.setSessionSettings (Runtime class dictionary)
- helpers.tips._RankedTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._RankedTipsCriteria - **DECLARES_METHOD** -> helpers.tips._RankedTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.tips._WinbackTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._WinbackTipsCriteria - **DECLARES_METHOD** -> helpers.tips._WinbackTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._WinbackTipsCriteria - **DECLARES_METHOD** -> helpers.tips._WinbackTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EpicBattleTipsCriteria - **DECLARES_METHOD** -> helpers.tips._EpicBattleTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria - **DECLARES_METHOD** -> helpers.tips._EpicBattleTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria - **DECLARES_METHOD** -> helpers.tips._EpicBattleTipsCriteria.find (Runtime class dictionary)
- helpers.tips._MechanicsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.tips._MechanicsValidator - **DECLARES_METHOD** -> helpers.tips._MechanicsValidator.validate (Runtime class dictionary)
- helpers.tips - **IMPORTS** -> nations (Runtime module namespace reference)
- helpers.tips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- helpers.tips.ExactTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips.ExactTipsCriteria - **DECLARES_METHOD** -> helpers.tips.ExactTipsCriteria.find (Runtime class dictionary)