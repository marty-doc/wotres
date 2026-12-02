# gui.game_control.clan_notification_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.game_control.clan_notification_controller
- **Objects:** 196
- **Updated:** 2026-12-02 11:05:15

## Objects

### gui.game_control.clan_notification_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/clan_notification_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "CLAN_NEWS_SEEN", 
    "CLAN_NOTIFICATION_COUNTERS", 
    "ClanNotificationController", 
    "ClansConfig", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameWindowController", 
    "IAppLoader", 
    "IClanNotificationController", 
    "ILobbyContext", 
    "IWebController", 
    "MethodsRules", 
    "POP_UP_CRITERIA", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "createNotificationWebHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getClanQuestURL", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.AccountSettings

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

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.game_control.clan_notification_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.clan_notification_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.CLAN_NEWS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

clanNewsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.CLAN_NOTIFICATION_COUNTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ClanButtonNewsCounters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CLAN_NEWS_ALIAS", 
    "DEPRECATED_ALIASES", 
    "_ClanNotificationController__addListeners", 
    "_ClanNotificationController__appLoader", 
    "_ClanNotificationController__clansCtrl", 
    "_ClanNotificationController__getBrowserView", 
    "_ClanNotificationController__lobbyContext", 
    "_ClanNotificationController__onServerSettingsChange", 
    "_ClanNotificationController__processClanNewsNotification", 
    "_ClanNotificationController__removeListeners", 
    "_getUrl", 
    "_openWindow", 
    "getCounters", 
    "hideWindow", 
    "newsCounter", 
    "onAvatarBecomePlayer", 
    "onLobbyInited", 
    "resetCounters", 
    "setCounters", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_window_controller.GameWindowController", 
    "skeletons.gui.game_control.IClanNotificationController", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__getBrowserView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__processClanNewsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController._openWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController.newsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.ClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ClanNotificationController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.ClansConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN_SUPPLY_ENABLED", 
    "CRAFT_MACHINE_URL", 
    "NOTIFICATION_ENABLED", 
    "NOTIFICATION_START_TIME", 
    "ON_ENTER_CLAN_BONUS", 
    "QUEST_URL", 
    "SECTION_NAME", 
    "STRONGHOLD_EVENT_BATTLE_MODE", 
    "STRONGHOLD_EVENT_ENABLED", 
    "STRONGHOLD_EVENT_URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.clan_notification_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.Event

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.GameWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addListeners", 
    "_onSyncCompleted", 
    "_openWindow", 
    "_removeListeners", 
    "_showWindow", 
    "eventsCache", 
    "fini", 
    "getUrl", 
    "hideWindow", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameWindowController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.clan_notification_controller.GameWindowController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.GameWindowController._openWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.clan_notification_controller.GameWindowController._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.GameWindowController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Entities and Components

### gui.game_control.clan_notification_controller.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.game_control.clan_notification_controller.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext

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

### gui.game_control.clan_notification_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.clan_notification_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.clan_notification_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.clan_notification_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_notification_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.clan_notification_controller.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.clan_notification_controller.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_notification_controller.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.SFViewLoadParams"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.game_control.clan_notification_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.clan_notification_controller.createNotificationWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.clan_notification_controller.getClanQuestURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.game_control.clan_notification_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.clan_notification_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.clan_notification_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.clan_notification_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.clan_notification_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.clan_notification_controller.GameWindowController - **INHERITS** -> skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.getUrl (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController._showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController._removeListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController._addListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController._openWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.GameWindowController.hideWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.delayable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.delay (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.isSkipable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.skip (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.clear (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.processDelayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.game_control.clan_notification_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.clan_notification_controller.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.clan_notification_controller.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClansConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.clan_notification_controller.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.clan_notification_controller.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.clan_notification_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.clan_notification_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController - **INHERITS** -> skeletons.gui.game_window_controller.GameWindowController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IClanNotificationController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._openWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__removeListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.resetCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._getUrl (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.onLobbyInited (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__getBrowserView (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__addListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_PROPERTY** -> gui.game_control.clan_notification_controller.ClanNotificationController.newsCounter (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__processClanNewsNotification (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.ClanNotificationController.hideWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.init (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.clan_notification_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.clan_notification_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.clan_notification_controller.Event - **DECLARES_METHOD** -> gui.game_control.clan_notification_controller.Event.clear (Runtime class dictionary)