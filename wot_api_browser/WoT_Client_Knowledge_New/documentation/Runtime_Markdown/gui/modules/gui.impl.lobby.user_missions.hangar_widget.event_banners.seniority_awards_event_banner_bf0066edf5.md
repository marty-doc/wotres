# gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner
- **Objects:** 159
- **Updated:** 2026-12-02 11:13:43

## Objects

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IEventsService", 
    "ISeniorityAwardsController", 
    "NotificationPriorityLevel", 
    "R", 
    "SeniorityAwards", 
    "SeniorityAwardsBannerTooltip", 
    "SeniorityAwardsEventBanner", 
    "StandardEventBanner", 
    "SystemMessages", 
    "_ACTIVE_STATES", 
    "_INTRO_BORDER_COLOR", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "showEntryPointUnavailableError", 
    "showSeniorityAwards"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Controls and Input

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_WELCOME_SCREEN_SHOWN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SeniorityAwardsBannerTooltip__seniorityCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_onLoading", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_SeniorityAwardsEventBanner__isBannerSettingSet", 
    "_SeniorityAwardsEventBanner__setBannerSetting", 
    "_eventsService", 
    "_getState", 
    "_hasRewardsToClaim", 
    "_onUpdate", 
    "_seniorityCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner._INTRO_BORDER_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#D47962

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.showEntryPointUnavailableError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.showSeniorityAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwards - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.isAvailable (Runtime property descriptor)