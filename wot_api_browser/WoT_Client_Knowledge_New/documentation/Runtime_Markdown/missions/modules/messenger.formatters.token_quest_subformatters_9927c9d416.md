# messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/messenger.formatters.token_quest_subformatters
- **Objects:** 350
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 95, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "AccountSettings", 
    "AsyncTokenQuestsSubFormatter", 
    "BADGES_BLOCK", 
    "BattleMattersAwardsFormatter", 
    "BattleMattersAwardsFormatterBase", 
    "BattleMattersClientAwardsFormatter", 
    "BattleMattersQuestAchievesFormatter", 
    "BattlePassAutoSelectRewardsFormatter", 
    "BattlePassDefaultAwardsFormatter", 
    "BattlePassQuestAchievesFormatter", 
    "CollectionsFormatter", 
    "CrewPerksFormatter", 
    "Currency", 
    "DB_ID_TO_RECORD", 
    "EOL", 
    "IBattleMattersController", 
    "ICollectionsSystemController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "ISeniorityAwardsController", 
    "ISystemMessages", 
    "ITokenQuestsSubFormatter", 
    "IWinbackController", 
    "IWotPlusController", 
    "InvoiceReceivedFormatter", 
    "LootBoxTokenQuestFormatter", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "QuestAchievesFormatter", 
    "R", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_YEAR_POSITION", 
    "RECORD_DB_IDS", 
    "RankedDossierKeys", 
    "RankedFinalTokenQuestFormatter", 
    "RankedQuestAchievesFormatter", 
    "RankedSeasonTokenQuestFormatter", 
    "RankedTokenQuestFormatter", 
    "RankedYearLeaderFormatter", 
    "RecruitQuestsFormatter", 
    "SYS_MESSAGE_TYPE", 
    "SeniorityAwardsFormatter", 
    "SeniorityAwardsQuestAchievesFormatter", 
    "SeniorityAwardsVehicleSelectedFormatter", 
    "ServiceChannelFormatter", 
    "ServiceChannelMessage", 
    "SkipNotificationFormatter", 
    "SteamCompletionFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TOP_LEAGUE_ID", 
    "TimeFormatter", 
    "TokenQuestsSubFormatter", 
    "UNDEFINED_LEAGUE_ID", 
    "WaitItemsSyncFormatter", 
    "WinbackClientRewardFormatter", 
    "WinbackQuestAchievesFormatter", 
    "WinbackRewardFormatter", 
    "WinbackRewardFormatterBase", 
    "WotPlusAttendanceRewardsFormatter", 
    "WotPlusAttendanceRewardsFormatterTestSMViewer", 
    "YEAR_POINTS_TOKEN", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "first", 
    "g_settings", 
    "getBonuses", 
    "getCustomizationItemData", 
    "getIdxFromQuestID", 
    "getMergedBonusesFromDicts", 
    "getRewardsForQuests", 
    "getSourceIdFromQuest", 
    "isACEmailConfirmationQuest", 
    "logging", 
    "popCollectionEntitlements", 
    "range", 
    "ranked_helpers", 
    "re", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### messenger.formatters.token_quest_subformatters.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleMattersAwardsFormatterBase__AWARD_TYPE", 
    "_BattleMattersAwardsFormatterBase__MESSAGE_TEMPLATE", 
    "_BattleMattersAwardsFormatterBase__TOKEN_TYPE", 
    "_BattleMattersAwardsFormatterBase__battleMattersController", 
    "_BattleMattersAwardsFormatterBase__buildMessage", 
    "_format", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._BattleMattersAwardsFormatterBase__buildMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleMattersQuestAchievesFormatter__battleMattersController", 
    "_processTokens", 
    "isWithSelectableReward"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter.isWithSelectableReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, awardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BULLET", 
    "_BattlePassQuestAchievesFormatter__getFormattedStyleProgress", 
    "_BattlePassQuestAchievesFormatter__offersProvider", 
    "_BattlePassQuestAchievesFormatter__processLootBoxTokens", 
    "_BattlePassQuestAchievesFormatter__processRewardChoiceTokens", 
    "_BattlePassQuestAchievesFormatter__processStyleTokens", 
    "_extractAchievements", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__getFormattedStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processLootBoxTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processRewardChoiceTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Progression and Economy

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processStyleTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CollectionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsFormatter__BULLET", 
    "_CollectionsFormatter__formatItems", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CollectionsFormatter._CollectionsFormatter__formatItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CollectionsFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CrewPerksFormatter__MESSAGE_TEMPLATE", 
    "_CrewPerksFormatter__QUEST_PREFIX", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.EOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**




**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### messenger.formatters.token_quest_subformatters.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication, Store and Purchases

### messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.formatters.token_quest_subformatters.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.formatters.token_quest_subformatters.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### messenger.formatters.token_quest_subformatters.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDossierPopUps", 
    "_isQuestOfThisGroup", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._getDossierPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierData, popUpRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_InvoiceReceivedFormatter__DESTROY_PAIR_MODIFICATIONS_MSG_TEMPLATE", 
    "_InvoiceReceivedFormatter__INVALID_TYPE_ASSET", 
    "_InvoiceReceivedFormatter__assetHandlers", 
    "_InvoiceReceivedFormatter__auxMessagesHandlers", 
    "_InvoiceReceivedFormatter__blueprintsTemplateKeys", 
    "_InvoiceReceivedFormatter__currencyToInvoiceAsset", 
    "_InvoiceReceivedFormatter__eventsCache", 
    "_InvoiceReceivedFormatter__formatBlueprintsString", 
    "_InvoiceReceivedFormatter__getBerthsString", 
    "_InvoiceReceivedFormatter__getBlueprintContext", 
    "_InvoiceReceivedFormatter__getDiscardPairModificationsMsg", 
    "_InvoiceReceivedFormatter__getDossierString", 
    "_InvoiceReceivedFormatter__getEntitlementsString", 
    "_InvoiceReceivedFormatter__getFinOperationString", 
    "_InvoiceReceivedFormatter__getItemsString", 
    "_InvoiceReceivedFormatter__getL10nDescription", 
    "_InvoiceReceivedFormatter__getLootBoxString", 
    "_InvoiceReceivedFormatter__getMetaUrlData", 
    "_InvoiceReceivedFormatter__getPlatformCurrenciesString", 
    "_InvoiceReceivedFormatter__getPrestigePointsString", 
    "_InvoiceReceivedFormatter__getRankedBonusBattlesString", 
    "_InvoiceReceivedFormatter__getSlotsString", 
    "_InvoiceReceivedFormatter__getTankPremiumString", 
    "_InvoiceReceivedFormatter__getTankmenFreeXPString", 
    "_InvoiceReceivedFormatter__getTokensString", 
    "_InvoiceReceivedFormatter__getVehicleInfo", 
    "_InvoiceReceivedFormatter__getVehicleName", 
    "_InvoiceReceivedFormatter__goodiesCache", 
    "_InvoiceReceivedFormatter__messageTemplateKeys", 
    "_InvoiceReceivedFormatter__operationTemplateKeys", 
    "_InvoiceReceivedFormatter__prerocessRareAchievements", 
    "_InvoiceReceivedFormatter__processRentVehicleData", 
    "_InvoiceReceivedFormatter__purchaseCache", 
    "_InvoiceReceivedFormatter__waitForSyncData", 
    "_composeOperations", 
    "_formatAmount", 
    "_formatData", 
    "_formatPurchase", 
    "_getCompensationString", 
    "_getCustomizationCompensationString", 
    "_getMessageTemplateKey", 
    "_getOperationTimeString", 
    "_getVehicleNames", 
    "_processCompensations", 
    "canBeEmpty", 
    "format", 
    "getBlueprintString", 
    "getCustomizationCompensationString", 
    "getEnhancementsString", 
    "getEntitlementsString", 
    "getGoodiesString", 
    "getInvoiceDataAuxMessages", 
    "getRankedBonusBattlesString", 
    "getTankmenString", 
    "getVehiclesCompensationString", 
    "getVehiclesString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, berths)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, persistentBattles, dailyBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, assetType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, assetType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, assetType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication, Store and Purchases

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCompensationString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compensationMoney, strItemNames, htmlTplPostfix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCustomizationCompensationString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compensationMoney, strItemType, strItemName, amount, htmlTplPostfix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getOperationTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getBlueprintString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEnhancementsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, enhancements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getGoodiesString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication, Store and Purchases

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getRankedBonusBattlesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (persistentBattles, dailyBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxTokenQuestFormatter__TEMPLATE_NAME", 
    "_LootBoxTokenQuestFormatter__getInvoiceFormatMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._LootBoxTokenQuestFormatter__getInvoiceFormatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RANKEDBATTLES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RANKED_YEAR_POSITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rankedYearPosition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedDossierKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_RankedFinalTokenQuestFormatter__HTML_COMPENSATION_TEMPLATE", 
    "_RankedFinalTokenQuestFormatter__HTML_POINTS_TEMPLATE", 
    "_RankedFinalTokenQuestFormatter__MESSAGE_TEMPLATE_NAME", 
    "_RankedFinalTokenQuestFormatter__MESSAGE_TEMPLATE_WITHOUT_AWARDS_NAME", 
    "_RankedFinalTokenQuestFormatter__generatePointsTemplate", 
    "_RankedFinalTokenQuestFormatter__rankedController", 
    "_isQuestOfThisGroup", 
    "format", 
    "getPopUps"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._RankedFinalTokenQuestFormatter__generatePointsTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, questData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_RankedQuestAchievesFormatter__awardsStyles", 
    "_RankedQuestAchievesFormatter__getSelectableAwardCount", 
    "_RankedQuestAchievesFormatter__getYearPointsAmount", 
    "_RankedQuestAchievesFormatter__offersDP", 
    "_RankedQuestAchievesFormatter__packAward", 
    "_RankedQuestAchievesFormatter__rankAwardsFormatters", 
    "_processTokens", 
    "packAwards", 
    "packRankAwards"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getSelectableAwardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, awardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getYearPointsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, awardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__packAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardsDict, formattersList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packRankAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedYearLeaderFormatter__formatFullMessage", 
    "_RankedYearLeaderFormatter__formatShortMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatFullMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yearPosition, rewardsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatShortMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RecruitQuestsFormatter__TEMPLATE_NAME", 
    "_RecruitQuestsFormatter__eventsCache", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MESSAGE_TEMPLATE", 
    "_MESSAGE_TEMPLATE_WITH_SELECTION", 
    "_buildMessage", 
    "_isQuestOfThisGroup", 
    "_seniorityAwardCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._buildMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SkipNotificationFormatter__NOTIFICATION_QUEST_POSTFIX", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TOP_LEAGUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WinbackQuestAchievesFormatter__winbackController", 
    "_formatDiscounts", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getSelectableRewards"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._formatDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.getSelectableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, awardsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.YEAR_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rb2021

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.token_quest_subformatters.getBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.getCustomizationItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.token_quest_subformatters.getSourceIdFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.popCollectionEntitlements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.token_quest_subformatters.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._RankedFinalTokenQuestFormatter__generatePointsTemplate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._LootBoxTokenQuestFormatter__getInvoiceFormatMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter.isWithSelectableReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._BattleMattersAwardsFormatterBase__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.CrewPerksFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.CrewPerksFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.config (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.cache (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollections (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.CollectionsFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.CollectionsFormatter._CollectionsFormatter__formatItems (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.Currency - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.Currency.currencyExternalName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.Currency.currencyInternalName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.Currency.convertExternal (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getYearPointsAmount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packRankAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__packAward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getSelectableAwardCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.getSelectableRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._formatDiscounts (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISystemMessages.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ISystemMessages.proto (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISystemMessages.destroy (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISystemMessages.pushMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processLootBoxTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__getFormattedStyleProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processStyleTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processRewardChoiceTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setManualData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getNotificationDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setUIFlag (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefaults (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._getValue (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.completeVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setCounters (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getFavorites (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.clearCache (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getCounters (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._readSection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getNewbieHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setNewbieHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._readUserSection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.isCleanPC (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getBattleHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getUIFlag (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getFilter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.rebindKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.convert (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setFavorites (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getSettingsDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setBattleHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setFilter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getManualData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings._setValue (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.onSettingsChanging (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.clearVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.AccountSettings.setSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatShortMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatFullMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.update (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.clear (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SkipNotificationFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SkipNotificationFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCustomizationCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getRankedBonusBattlesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatAmount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEnhancementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getBlueprintString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getOperationTimeString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatPurchase (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getGoodiesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__formatBlueprintsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getCustomizationCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getInvoiceDataAuxMessages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEntitlementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._processCompensations (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getTankmenString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getMessageTemplateKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getVehicleNames (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientShields (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompensation (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearGap (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivisions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.runQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isUnset (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivision (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__makeCollectionMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getBigRewardData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getNotificationType (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._collectDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getSmallRewardData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WOT_PLUS_CONST (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> constants (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._WinbackRewardFormatterBase__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._BattlePassAutoSelectRewardsFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getStartTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getGoldReserve (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getState (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.hasSubscription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getExpiryTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getTier (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getTokensForLeague (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processStyles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getRankedTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatTokenQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__R_NOTIFICATIONS (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonExtra (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processBadges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatSeasonProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer - **INHERITS** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._collectDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.parseOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isFinished (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IWinbackController.winbackPromoURL (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.getQuestType (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.getQuestIdx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IWinbackController.winbackConfig (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IWinbackController.winbackQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isPromoEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isModeAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter._BASIC_FORMATER (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.range.count (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.range.index (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.range.stop (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.range.start (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.range.step (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.fini (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinished (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.progressWatcher (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.showAwardView (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isPaused (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage - **INHERITS** -> messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage - **DECLARES_PROPERTY** -> messenger.formatters.token_quest_subformatters.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.ServiceChannelMessage.fromChatAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._SteamCompletionFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.SteamCompletionFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.chain - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.chain.from_iterable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.chain - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.chain.next (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters - **IMPORTS** -> re (Runtime module namespace reference)