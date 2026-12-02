# gui.game_control.achievements_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.achievements_controller
- **Objects:** 183
- **Updated:** 2026-12-02 11:05:10

## Objects

### gui.game_control.achievements_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/achievements_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS", 
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "AccountSettings", 
    "AchievementsController", 
    "AdvancedAchievementsSettingsManager", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IAchievementsController", 
    "IItemsCache", 
    "IS_NEEDED_SHOW_HINT_ACHIEVEMENT_CATALOG", 
    "MAIN_ADVANCED_ACHIEVEMENTS_PAGE_VISITED", 
    "PREV_ACHIEVEMENT_SCORE", 
    "PREV_CATEGORY_LIST_DATA", 
    "PREV_PLAYER_COLLECTION_PROGRESS", 
    "PREV_TROPHY_COUNT", 
    "ROOT_ACHIEVEMENT_IDS", 
    "SEEN_TROPHIES_ADVANCED_ACHIEVEMENTS", 
    "SYS_MESSAGE_TYPE", 
    "UNSEEN_ADVANCED_ACHIEVEMENTS", 
    "absolute_import", 
    "g_clientUpdateManager", 
    "g_messengerEvents", 
    "getters", 
    "iteritems", 
    "replace_none_kwargs", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.ADVANCED_ACHIEVEMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdvancedAchievements

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.achievements_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.achievements_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_AchievementsController__addUnseenAdvancedAchievements", 
    "_AchievementsController__dossierUpdateCallBack", 
    "_AchievementsController__getAdvancedAchievementsData", 
    "_AchievementsController__getDossierDescr", 
    "_AchievementsController__invalidateCache", 
    "_AchievementsController__onChatMessageReceived", 
    "_AchievementsController__updateCachedProgress", 
    "_AchievementsController__updateCachedScore", 
    "_AchievementsController__updateCachedTrophiesAchievements", 
    "_getEvents", 
    "fini", 
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onLobbyInited", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAchievementsController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__addUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__dossierUpdateCallBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__getAdvancedAchievementsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__getDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__invalidateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__onChatMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getAchievementByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getTotalAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getTotalUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_AdvancedAchievementsSettingsManager__settings", 
    "addSeenTrophiesAdvancedAchievements", 
    "addUnseenAdvancedAchievements", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getUnseenAdvancedAchievements", 
    "seeUnseenAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, unseenSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, unseenSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, seen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.achievements_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.achievements_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.achievements_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.achievements_controller.IAchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getAchievementByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getTotalAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IAchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.achievements_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.IS_NEEDED_SHOW_HINT_ACHIEVEMENT_CATALOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isNeededShowHintAchievementCatalog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.MAIN_ADVANCED_ACHIEVEMENTS_PAGE_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mainAdvancedAchievementsPageVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.PREV_ACHIEVEMENT_SCORE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prevAchievementScore

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.PREV_CATEGORY_LIST_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prevCategoryListData

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.PREV_PLAYER_COLLECTION_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prevPlayerCollectionProgress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.PREV_TROPHY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prevTrophyCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.SEEN_TROPHIES_ADVANCED_ACHIEVEMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

seenTrophiesAdvancedAchievements

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.UNSEEN_ADVANCED_ACHIEVEMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unseenAdvancedAchievements

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.achievements_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

## Relationships

- gui.game_control.achievements_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.stop (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.start (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.achievements_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.achievements_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.achievements_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.achievements_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.achievements_controller - **IMPORTS** -> advanced_achievements_client.getters (Runtime module namespace reference)
- gui.game_control.achievements_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.achievements_controller.AchievementsController - **INHERITS** -> skeletons.gui.game_control.IAchievementsController (Runtime class __bases__)
- gui.game_control.achievements_controller.AchievementsController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__dossierUpdateCallBack (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__getDossierDescr (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__getAdvancedAchievementsData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.fini (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__addUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__invalidateCache (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__onChatMessageReceived (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._getEvents (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.achievements_controller.Event - **DECLARES_METHOD** -> gui.game_control.achievements_controller.Event.clear (Runtime class dictionary)