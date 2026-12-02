# gui.game_control.battle_matters_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.game_control.battle_matters_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:12

## Objects

### gui.game_control.battle_matters_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/battle_matters_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BATTLE_MATTERS_COMPENSATION_QUEST_ID", 
    "BATTLE_MATTERS_INTERMEDIATE_QUEST_ID", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BattleMatters", 
    "BattleMattersController", 
    "BattleMattersHintsHelper", 
    "BattleMattersSelectableRewardManager", 
    "BigWorld", 
    "Configs", 
    "Enum", 
    "Event", 
    "EventManager", 
    "IBattleMattersController", 
    "IConnectionManager", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "OrderedDict", 
    "SELECTABLE_BONUS_NAME", 
    "SequenceNumber", 
    "VehiclesBonus", 
    "_BATTLE_MATTERS_UNLOCK_TOKEN", 
    "_BattleMattersProgressWatcher", 
    "_CLIENT_REWARD_IDX", 
    "_FinishState", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_playerEvents", 
    "getIdxFromQuest", 
    "isAllQuestsCompleted", 
    "itertools", 
    "server_settings", 
    "showBattleMattersReward", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.battle_matters_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.battle_matters_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_COMPENSATION_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

compensation_battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_INTERMEDIATE_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

intermediate_battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLES_COUNT_WITHOUT_PROGRESS", 
    "BATTLE_MATTERS_SETTINGS", 
    "LAST_BATTLE_TIME", 
    "LAST_QUEST_PROGRESS", 
    "QUEST_IDX_FOR_LAST_UPDATED_PROGRESS", 
    "REMINDER_LAST_DISPLAY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_BattleMattersController__addRewards", 
    "_BattleMattersController__battleMattersSelectableRewardMgr", 
    "_BattleMattersController__cachesAreReady", 
    "_BattleMattersController__checkDelayedReward", 
    "_BattleMattersController__connMgr", 
    "_BattleMattersController__eventsCache", 
    "_BattleMattersController__getConfig", 
    "_BattleMattersController__getRewardSequenceNumber", 
    "_BattleMattersController__getVehicleSelectableBonus", 
    "_BattleMattersController__itemsCache", 
    "_BattleMattersController__lobbyContext", 
    "_BattleMattersController__onConnected", 
    "_BattleMattersController__onDisconnected", 
    "_BattleMattersController__saveRewards", 
    "_BattleMattersController__subscribe", 
    "_BattleMattersController__unsubscribe", 
    "_BattleMattersController__update", 
    "_BattleMattersController__updateFinishState", 
    "_checkIsBattleMattersStateChanged", 
    "_getIsEnabled", 
    "_onItemsCacheSync", 
    "_onLobbyServerSettingChanged", 
    "_onServerSettingsChange", 
    "_onSyncCompleted", 
    "_showAward", 
    "_updateBattleMattersQuests", 
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "skeletons.gui.battle_matters.IBattleMattersController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__addRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__battleMattersSelectableRewardMgr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__cachesAreReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__checkDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventIsNeeded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getRewardSequenceNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardPosition, questsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getVehicleSelectableBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__saveRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__updateFinishState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._checkIsBattleMattersStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._onItemsCacheSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._onLobbyServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newServerSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController._updateBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.BattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.BattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleMattersHintsHelper__addHintsListeners", 
    "_BattleMattersHintsHelper__checkHints", 
    "_BattleMattersHintsHelper__getDefaultHints", 
    "_BattleMattersHintsHelper__onAccountBecomeNonPlayer", 
    "_BattleMattersHintsHelper__onAccountBecomePlayer", 
    "_BattleMattersHintsHelper__onDisconnected", 
    "_BattleMattersHintsHelper__onSettingsSyncCompleted", 
    "_BattleMattersHintsHelper__onStateChanged", 
    "_BattleMattersHintsHelper__removeHintsListeners", 
    "_BattleMattersHintsHelper__settingsCache", 
    "_BattleMattersHintsHelper__startHints", 
    "_BattleMattersHintsHelper__stopHints", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.battle_matters_controller.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.game_control.battle_matters_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.battle_matters_controller.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.SequenceNumber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.SequenceNumber._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.SequenceNumber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.battle_matters_controller._BATTLE_MATTERS_UNLOCK_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_matters_unlock

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleMattersProgressWatcher__isValidArenaBonusType", 
    "_BattleMattersProgressWatcher__onBackFromBattle", 
    "_BattleMattersProgressWatcher__onEnterInBattle", 
    "_BattleMattersProgressWatcher__resetBattlesCountWithoutProgress", 
    "_BattleMattersProgressWatcher__wasBattlePlayedToday", 
    "fini", 
    "getBattlesCountWithoutProgress", 
    "isFirstBattleWithoutProgressInSession", 
    "isJustBackFromBattle", 
    "onConnected", 
    "onDisconnected", 
    "onEventsCacheSyncCompleted", 
    "resetFirstBattleWithoutProgressInSessionFlag", 
    "resetJustFromBattleFlag", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__isValidArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onBackFromBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onEnterInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__resetBattlesCountWithoutProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__wasBattlePlayedToday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.getBattlesCountWithoutProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isFirstBattleWithoutProgressInSession

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isJustBackFromBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onEventsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentQuest, currentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetFirstBattleWithoutProgressInSessionFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetJustFromBattleFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._CLIENT_REWARD_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._FinishState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IS_FINISHED", 
    "IS_NOT_FINISHED", 
    "NOT_INITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller._FinishState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.battle_matters_controller._FinishState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.battle_matters_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.battle_matters_controller.getIdxFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.isAllQuestsCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.battle_matters_controller.showBattleMattersReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.game_control.battle_matters_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.battle_matters_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.battle_matters_controller.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.keys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.iteritems (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.pop (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.move_to_end (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.popitem (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.copy (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.iterkeys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.fromkeys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.setdefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.items (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.values (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.OrderedDict.itervalues (Runtime class dictionary)
- gui.game_control.battle_matters_controller._FinishState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller._FinishState - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._FinishState._member_type_ (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **INHERITS** -> skeletons.gui.battle_matters.IBattleMattersController (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._getIsEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._showAward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__checkDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__saveRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__addRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__subscribe (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getConfig (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.showAwardView (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isPaused (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._onItemsCacheSync (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__cachesAreReady (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__updateFinishState (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._updateBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__battleMattersSelectableRewardMgr (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__unsubscribe (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isFinished (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._onLobbyServerSettingChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getVehicleSelectableBonus (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.BattleMattersController.progressWatcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getRewardSequenceNumber (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isActive (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._checkIsBattleMattersStateChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController._onServerSettingsChange (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.game_control.battle_matters_controller.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.format (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.compensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.battle_matters_controller.BattleMatters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onBackFromBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__wasBattlePlayedToday (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__isValidArenaBonusType (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.updateState (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isJustBackFromBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetFirstBattleWithoutProgressInSessionFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isFirstBattleWithoutProgressInSession (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__resetBattlesCountWithoutProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onEnterInBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetJustFromBattleFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.getBattlesCountWithoutProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.SequenceNumber - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller.SequenceNumber - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.SequenceNumber._member_type_ (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.battle_matters_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.battle_matters_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Enum - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.battle_matters_controller.Enum - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.battle_matters_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.battle_matters_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.game_control.battle_matters_controller.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_PROPERTY** -> gui.game_control.battle_matters_controller.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isActive (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.battle_matters_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.battle_matters_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Configs - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.battle_matters_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.battle_matters_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Event - **DECLARES_METHOD** -> gui.game_control.battle_matters_controller.Event.clear (Runtime class dictionary)