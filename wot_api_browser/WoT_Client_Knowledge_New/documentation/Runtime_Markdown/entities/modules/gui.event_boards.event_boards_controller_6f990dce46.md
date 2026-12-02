# gui.event_boards.event_boards_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.event_boards.event_boards_controller
- **Objects:** 277
- **Updated:** 2026-12-02 11:05:02

## Objects

### gui.event_boards.event_boards_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/event_boards_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AccountSettings", 
    "ELEN_NOTIFICATIONS", 
    "EVENT_BOARDS", 
    "EVENT_STATE", 
    "EventBoardsController", 
    "EventBoardsGetEventDataCtx", 
    "EventBoardsGetHangarFlagCtx", 
    "EventBoardsGetLeaderboardCtx", 
    "EventBoardsGetMyEventTopCtx", 
    "EventBoardsGetMyLeaderboardPositionCtx", 
    "EventBoardsGetPlayerDataCtx", 
    "EventBoardsGetPlayerProgressionCtx", 
    "EventBoardsJoinEventCtx", 
    "EventBoardsLeaveEventCtx", 
    "EventBoardsSettings", 
    "HangarFlagData", 
    "IConnectionManager", 
    "IEventBoardController", 
    "IEventBoardsListener", 
    "IGlobalListener", 
    "IItemsCache", 
    "IPlayerProgression", 
    "IWebController", 
    "LeaderBoard", 
    "MISSIONS_CONSTANTS", 
    "MyInfoInLeaderBoard", 
    "Response", 
    "ResponseCodes", 
    "SET_DATA_STATUS_CODE", 
    "SM_TYPE", 
    "SUCCESS_STATUSES", 
    "SystemMessages", 
    "_crdt", 
    "_logger", 
    "_ms", 
    "_psr", 
    "adisp_async", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "logging", 
    "prb_getters", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.event_boards.event_boards_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.event_boards.event_boards_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.event_boards.event_boards_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.event_boards.event_boards_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.ELEN_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

elenNotifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.event_boards.event_boards_controller.EVENT_BOARDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 275, 
  "attribute_names": [
    "AWARDS_CLASS_AT_SPG", 
    "AWARDS_CLASS_HEAVYTANK", 
    "AWARDS_CLASS_LIGHTTANK", 
    "AWARDS_CLASS_MEDIUMTANK", 
    "AWARDS_CLASS_SPG", 
    "AWARDS_LEVEL", 
    "AWARDS_NATION_CHINA", 
    "AWARDS_NATION_CZECH", 
    "AWARDS_NATION_FRANCE", 
    "AWARDS_NATION_GERMANY", 
    "AWARDS_NATION_JAPAN", 
    "AWARDS_NATION_POLAND", 
    "AWARDS_NATION_SWEDEN", 
    "AWARDS_NATION_UK", 
    "AWARDS_NATION_USA", 
    "AWARDS_NATION_USSR", 
    "AWARDS_TOOLTIP_CLASS", 
    "AWARDS_TOOLTIP_LEVEL", 
    "AWARDS_TOOLTIP_NATION", 
    "AWARDS_VEHICLE", 
    "BADGESGROUP_TOOLTIP_HEADER", 
    "BADGE_TOOLTIP_DESCRIPTION", 
    "BLOCK_AWARD", 
    "BLOCK_OBJECTIVE", 
    "BLOCK_TASK", 
    "BUTTON_AWARDS", 
    "BUTTON_AWARDS_TOOLTIP", 
    "BUTTON_REGULATIONS", 
    "BUTTON_REGULATIONS_TOOLTIP", 
    "CONDITION_BATTLETYPE_RANDOM", 
    "CONDITION_BATTLETYPE_RANKED", 
    "CONDITION_BATTLETYPE_SQUADALLOWED", 
    "CONDITION_BATTLETYPE_SQUADNOTALLOWED", 
    "CONDITION_PRIMETIME_ANY", 
    "CONDITION_PRIMETIME_CHOSEN", 
    "CONDITION_VEHICLE_CHOSEN", 
    "CONDITION_VEHICLE_EXIST", 
    "CONDITION_VEHICLE_MISSING", 
    "CONDITION_VEHICLE_SINGLE", 
    "EXCEL_AWARD_TITLE", 
    "EXCEL_BTNCLOSE", 
    "EXCEL_GROUP_TITLE", 
    "EXCEL_HEADER_REASON_BATTLESLEFT", 
    "EXCEL_NODATA", 
    "EXCEL_PARTICIPATE_JOIN", 
    "EXCEL_PARTICIPATE_NOTPARTICIPATED", 
    "EXCEL_SUBHEADER", 
    "HEADER_PARTICIPATE_BUTTON_JOIN", 
    "HEADER_PARTICIPATE_BUTTON_LEAVE", 
    "HEADER_PARTICIPATE_FINISHED", 
    "HEADER_PARTICIPATE_NOTSTARTED", 
    "HEADER_PARTICIPATE_REASON_BYAGE", 
    "HEADER_PARTICIPATE_REASON_CANTJOIN", 
    "HEADER_PARTICIPATE_REASON_LEFTEVENT", 
    "HEADER_PARTICIPATE_STARTED", 
    "HEADER_TIMER", 
    "MAINTENANCE_BODY", 
    "MAINTENANCE_TITLE", 
    "MAINTENANCE_UPDATE", 
    "NOTIFICATION_BUTTONS_DETAILS", 
    "NOTIFICATION_EVENTFINISHED_BODY", 
    "NOTIFICATION_EVENTFINISHED_HEADER", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_CONDITIONSFAILED_BODY", 
    "NOTIFICATION_EVENTJOIN_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTSTARTED_BODY", 
    "NOTIFICATION_EVENTSTARTED_HEADER", 
    "NOTIFICATION_UNKNOWNERROR_BODY", 
    "ORDERS_TITLE", 
    "POPOVER_BUTTONS_CANCEL", 
    "POPOVER_BUTTONS_RATING", 
    "POPOVER_BUTTONS_SELECT", 
    "POPOVER_NOVEHICLES", 
    "POPOVER_RESETFILTER", 
    "POPOVER_TITLE", 
    "POPOVER_TITLE_VEHICLE", 
    "POPOVER_TOOLTIP_CLASS", 
    "POPOVER_TOOLTIP_LEVEL", 
    "POPOVER_TOOLTIP_NATION", 
    "SERVER_LIST", 
    "SERVER_NOSUITABLE_BODY", 
    "SERVER_NOSUITABLE_HEADER", 
    "SERVER_NOSUITABLE_SERVER", 
    "STATUS_BESTRESULTS_MANY", 
    "STATUS_BESTRESULTS_ONE", 
    "STATUS_CANTJOIN_NOTAVAILABLE", 
    "STATUS_CANTJOIN_REASON_BANNED", 
    "STATUS_CANTJOIN_REASON_BYAGE", 
    "STATUS_CANTJOIN_REASON_BYBATTLESCOUNT", 
    "STATUS_CANTJOIN_REASON_BYWINRATEHIGH", 
    "STATUS_CANTJOIN_REASON_BYWINRATELOW", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_MANY", 
    "STATUS_CANTJOIN_REASON_MORETHANONE", 
    "STATUS_CANTJOIN_REASON_OUTOFRATING", 
    "STATUS_CANTJOIN_REASON_SPECIAL", 
    "STATUS_CANTJOIN_REASON_VEHICLESMISSING", 
    "STATUS_PARTICIPATE_CANTJOIN", 
    "STATUS_PARTICIPATE_NEEDMOREBATTLES", 
    "STATUS_PARTICIPATE_NOTPARTICIPATED", 
    "SUMMARY_AVERAGEDAMAGE", 
    "SUMMARY_AVERAGEDAMAGEASSISTED", 
    "SUMMARY_AVERAGEXP", 
    "SUMMARY_BATTLES", 
    "SUMMARY_DAMAGE", 
    "SUMMARY_DAMAGEASSIST", 
    "SUMMARY_DAMAGEBLOCKED", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_AWARD", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_GROUP", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_POSITION", 
    "SUMMARY_DESCRIPTION_MAX_CLASS", 
    "SUMMARY_DESCRIPTION_MAX_ENUM", 
    "SUMMARY_DESCRIPTION_MAX_LEVEL", 
    "SUMMARY_DESCRIPTION_MAX_NATION", 
    "SUMMARY_DESCRIPTION_MAX_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMN_NATION", 
    "SUMMARY_DESCRIPTION_SUMN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMSEQN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUM_CLASS", 
    "SUMMARY_DESCRIPTION_SUM_ENUM", 
    "SUMMARY_DESCRIPTION_SUM_LEVEL", 
    "SUMMARY_DESCRIPTION_SUM_NATION", 
    "SUMMARY_DESCRIPTION_SUM_VEHICLE", 
    "SUMMARY_DESTROYEDVEHICLES", 
    "SUMMARY_FIGHTINSQUAAD", 
    "SUMMARY_FIGHTNOTINSQUAAD", 
    "SUMMARY_ORIGINALXP", 
    "SUMMARY_PARAM_ALL_ENUM", 
    "SUMMARY_PARAM_MAX_DAMAGEASSISTED", 
    "SUMMARY_PARAM_MAX_DAMAGEDEALT", 
    "SUMMARY_PARAM_MAX_ORIGINALXP", 
    "SUMMARY_PARAM_MAX_XP", 
    "SUMMARY_PARAM_SUMALL_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMALL_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMALL_ORIGINALXP", 
    "SUMMARY_PARAM_SUMALL_WINS", 
    "SUMMARY_PARAM_SUMALL_XP", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMMSEQN_XP", 
    "SUMMARY_PARAM_SUMN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMN_XP", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMSEQN_XP", 
    "SUMMARY_POSITION", 
    "SUMMARY_RESULT_DRAW", 
    "SUMMARY_RESULT_ENUM", 
    "SUMMARY_RESULT_LOSS", 
    "SUMMARY_RESULT_WIN", 
    "SUMMARY_STATUS", 
    "SUMMARY_WINRATE", 
    "TABLE_HEADER_PLAYER", 
    "TABLE_HEADER_POSITION", 
    "TABLE_SELECTPARTICIPATEBTN", 
    "TABLE_SELECTRATINGBTN", 
    "TABLE_SELECTREGISTRATIONBTN", 
    "TABLE_STRIPE_ALL_TITLE_ENUM", 
    "TABLE_STRIPE_BRONZE_TITLE", 
    "TABLE_STRIPE_GOLDCUSTOM_TITLE", 
    "TABLE_STRIPE_GOLD_TITLE", 
    "TABLE_STRIPE_IRON_TITLE", 
    "TABLE_STRIPE_SILVER_TITLE", 
    "TABLE_STRIPE_WOOD_TITLE", 
    "TASK_EVENTTYPE_ALL", 
    "TASK_EVENTTYPE_CLASS", 
    "TASK_EVENTTYPE_ENUM", 
    "TASK_EVENTTYPE_LEVEL", 
    "TASK_EVENTTYPE_NATION", 
    "TASK_EVENTTYPE_VEHICLE", 
    "TASK_OBJECTIVE_ALL_ENUM", 
    "TASK_OBJECTIVE_MAX_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_MAX_DAMAGEDEALT", 
    "TASK_OBJECTIVE_MAX_ORIGINALXP", 
    "TASK_OBJECTIVE_MAX_XP", 
    "TASK_OBJECTIVE_SUM_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_SUM_DAMAGEDEALT", 
    "TASK_OBJECTIVE_SUM_ORIGINALXP", 
    "TASK_OBJECTIVE_SUM_WINS", 
    "TASK_OBJECTIVE_SUM_XP", 
    "TASK_OBJPARAM_DAMAGEASSISTED", 
    "TASK_OBJPARAM_DAMAGEDEALT", 
    "TASK_OBJPARAM_ORIGINALXP", 
    "TASK_OBJPARAM_WINS", 
    "TASK_OBJPARAM_XP", 
    "TASK_SELECTION_ENUM", 
    "TASK_SELECTION_MAX", 
    "TASK_SELECTION_SUMALL", 
    "TASK_SELECTION_SUMMSEQN", 
    "TASK_SELECTION_SUMN", 
    "TASK_SELECTION_SUMSEQN", 
    "TIME_DAY_ENUM", 
    "TIME_DAY_TODAY", 
    "TIME_DAY_TOMORROW", 
    "TIME_DAY_YESTERDAY", 
    "TIME_EVENTFINISHED", 
    "TIME_PERIOD_DAY", 
    "TIME_PERIOD_ENUM", 
    "TIME_PERIOD_HOUR", 
    "TIME_PERIOD_MINUTE", 
    "TIME_TIMETO_END", 
    "TIME_TIMETO_ENDREGISTRATION", 
    "TIME_TIMETO_START", 
    "TOOLTIP_AWARDICON", 
    "TOOLTIP_TOP_AMOUNT_ENUM", 
    "TOOLTIP_TOP_AMOUNT_ORIGINALXP", 
    "TOOLTIP_TOP_AMOUNT_XP", 
    "TOOLTIP_TOP_DESCRIPTION_ALL_ENUM", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_XP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_WINS", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_XP", 
    "TOOLTIP_TOP_NOREWARDGROUP", 
    "TOOLTIP_TOP_REWARDGROUP", 
    "TOP_AVERAGEXP", 
    "TOP_PARTICIPATION_NOTFULL", 
    "TOP_PARTICIPATION_NOTINTOP", 
    "TOP_PARTICIPATION_NOTPARTICIPATED", 
    "TOP_POSITION", 
    "TOP_REASON_NOTFULL", 
    "VEHICLES_LEVEL", 
    "VEHICLES_TOOLTIP_CLASS", 
    "VEHICLES_TOOLTIP_LEVEL", 
    "VEHICLES_TOOLTIP_NATION", 
    "VEHICLES_VEHICLE", 
    "VEHICLES_VEHICLE_TOOLTIP", 
    "summary_description_max", 
    "summary_description_sum", 
    "summary_description_sumn", 
    "summary_description_sumseqn", 
    "summary_param_all", 
    "summary_result", 
    "table_stripe_all_title", 
    "task_eventtype", 
    "task_objective_all", 
    "task_selection", 
    "time_day", 
    "time_period", 
    "tooltip_top_amount", 
    "tooltip_top_description_all"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumseqn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_param_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.table_stripe_all_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_eventtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_objective_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.time_day

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.time_period

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_amount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_description_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EVENT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_EventBoardsController__checkStartedFinishedEvents", 
    "_EventBoardsController__complexWarningNotification", 
    "_EventBoardsController__getAvailableVehicles", 
    "_EventBoardsController__handleJoinEventNotification", 
    "_EventBoardsController__handleLeaveEventNotification", 
    "_EventBoardsController__handleResponseNotifications", 
    "_EventBoardsController__isSuccessResponse", 
    "_EventBoardsController__standardErrorNotification", 
    "clanController", 
    "cleanEventsData", 
    "connectionMgr", 
    "fini", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "itemsCache", 
    "joinEvent", 
    "leaveEvent", 
    "sendRequest", 
    "updateHangarFlag"
  ], 
  "bases": [
    "skeletons.gui.event_boards_controllers.IEventBoardController", 
    "gui.event_boards.listener.IEventBoardsListener", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__checkStartedFinishedEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTabVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__complexWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (header, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__getAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleJoinEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleLeaveEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleResponseNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__isSuccessResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__standardErrorNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.event_boards.event_boards_controller.EventBoardsController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.EventBoardsController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.EventBoardsController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_controller.EventBoardsController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventBoardsGetLeaderboardCtx__eventID", 
    "_EventBoardsGetLeaderboardCtx__leaderboardID", 
    "_EventBoardsGetLeaderboardCtx__pageNumber", 
    "getEventID", 
    "getLeaderboardID", 
    "getPageNumber", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBoardsGetMyEventTopCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBoardsGetMyLeaderboardPositionCtx__eventID", 
    "_EventBoardsGetMyLeaderboardPositionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBoardsGetPlayerProgressionCtx__eventID", 
    "_EventBoardsGetPlayerProgressionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBoardsJoinEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBoardsLeaveEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.EventBoardsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cleanEventsData", 
    "fini", 
    "getEventsSettings", 
    "getMyEventsTop", 
    "getPlayerEventsData", 
    "hasEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.getEventsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.getMyEventsTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.EventBoardsSettings.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.HangarFlagData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "_HangarFlagData__isDataStructureValid", 
    "canJoin", 
    "cleanEventsData", 
    "getHangarFlags", 
    "isRegistered", 
    "isSpecialAccount", 
    "setData", 
    "wasCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData._HangarFlagData__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.canJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.getHangarFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.isRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.isSpecialAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.HangarFlagData.wasCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.event_boards.event_boards_controller.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_controller.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.IEventBoardsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IEventBoardsListener.onUpdateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Hangar and Garage

### gui.event_boards.event_boards_controller.IGlobalListener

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.event_boards.event_boards_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IPlayerProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.IPlayerProgression._isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IPlayerProgression"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.IPlayerProgression.fromRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rawData, eventID, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IPlayerProgression"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.IWebController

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.event_boards.event_boards_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.event_boards.event_boards_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CALCULATION_METHODS_EXPECTED_FIELDS", 
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "EXPECTED_FIELDS_META_REWARDS", 
    "_LeaderBoard__isDataStructureValid", 
    "getExcelItems", 
    "getLastLeaderboardRecalculationTS", 
    "getLeaderboardID", 
    "getLeaderboardType", 
    "getNextLeaderboardRecalculationTS", 
    "getPageNumber", 
    "getPagesAmount", 
    "getRecalculationInterval", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard._LeaderBoard__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, infoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getExcelItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getLastLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getNextLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getPagesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getRecalculationInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.LeaderBoard.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.event_boards_controller.LeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MISSIONS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ELEN_EVENT_FINISHED_NOTIFICATION", 
    "ELEN_EVENT_STARTED_NOTIFICATION", 
    "ELEN_EVENT_TAB_VISITED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "_MyInfoInLeaderBoard__isDataStructureValid", 
    "getBattlesCount", 
    "getClanColor", 
    "getClanTag", 
    "getEventID", 
    "getIsInsideViewsize", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getPageNumber", 
    "getRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getIsInsideViewsize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLastInLeaderboardValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, eventID, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.event_boards_controller.Response"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.SET_DATA_STATUS_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "OK", 
    "RETURN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller._crdt

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.event_boards.event_boards_controller._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller._psr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BYAGE", 
    "BYBAN", 
    "BYBATTLESCOUNT", 
    "BYWINRATE", 
    "SPECIALACCOUNT", 
    "VEHICLESMISSING", 
    "WASUNREGISTERED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.event_boards.event_boards_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

## Relationships

- gui.event_boards.event_boards_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.invalidate (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.addListener (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.stop (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.login (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.removeListener (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getLimits (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IWebController.isStarted (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.start (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.init (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.changeState (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getStateID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getIsInsideViewsize (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.isSuccess (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.getExtraCode (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.getTxtString (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.getCode (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.getHeaders (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.Response.getData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.event_boards.event_boards_controller.IPlayerProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IPlayerProgression - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IPlayerProgression - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IPlayerProgression.fromRawData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardsListener - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IEventBoardsListener - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.event_boards.event_boards_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.event_boards.event_boards_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IItemsCache.items (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IItemsCache.update (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IItemsCache.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IItemsCache.init (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.convert (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.url (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.event_boards.event_boards_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.event_boards.event_boards_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.event_boards.event_boards_controller - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.event_boards.event_boards_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.event_boards.event_boards_controller.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IEventBoardController.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData._HangarFlagData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.wasCanceled (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.isSpecialAccount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.canJoin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.getHangarFlags (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.isRegistered (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.HangarFlagData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller._psr - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller._crdt - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **INHERITS** -> skeletons.gui.event_boards_controllers.IEventBoardController (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController - **INHERITS** -> gui.event_boards.listener.IEventBoardsListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleLeaveEventNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__complexWarningNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleResponseNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__isSuccessResponse (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.sendRequest (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.leaveEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.joinEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__checkStartedFinishedEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleJoinEventNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__getAvailableVehicles (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__standardErrorNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsController.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.getEventsSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsSettings.getMyEventsTop (Runtime class dictionary)
- gui.event_boards.event_boards_controller.SET_DATA_STATUS_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EVENT_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx - **INHERITS** -> gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MISSIONS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.LeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard - **DECLARES_METHOD** -> gui.event_boards.event_boards_controller.LeaderBoard.getPageNumber (Runtime class dictionary)