# grinch.gui.game_control.grinch_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.gui.game_control.grinch_controller
- **Objects:** 234
- **Updated:** 2026-12-02 11:00:25

## Objects

### grinch.gui.game_control.grinch_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/game_control/grinch_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_VEHICLE", 
    "Configs", 
    "Event", 
    "EventStates", 
    "FUNCTIONAL_FLAG", 
    "GrinchConfig", 
    "GrinchController", 
    "GrinchPrbRandomHintManager", 
    "IGlobalListener", 
    "IGrinchController", 
    "ILobbyContext", 
    "ISystemMessages", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PeriodType", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "isEndedEventNotificationShown", 
    "isFinishedNotificationShown", 
    "isStartEventNotificationShown", 
    "logging", 
    "makeTupleByDict", 
    "setEndedEventNotificationShown", 
    "setFinishedNotificationShown", 
    "setStartEventNotificationShown", 
    "showDefaultHangar", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### grinch.gui.game_control.grinch_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### grinch.gui.game_control.grinch_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### grinch.gui.game_control.grinch_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### grinch.gui.game_control.grinch_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### grinch.gui.game_control.grinch_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.CURRENT_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

current

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### grinch.gui.game_control.grinch_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.EventStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.EventStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.EventStates"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "grinch.helpers.server_settings.GrinchConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_GrinchController__checkForAvailabilityUpdate", 
    "_GrinchController__clear", 
    "_GrinchController__dispatchEventStateNotification", 
    "_GrinchController__getNotificationTimer", 
    "_GrinchController__getTimer", 
    "_GrinchController__lobbyContext", 
    "_GrinchController__onPrbDispatcherCreated", 
    "_GrinchController__onServerSettingsChanged", 
    "_GrinchController__resetTimer", 
    "_GrinchController__showNotification", 
    "_GrinchController__systemMessages", 
    "_GrinchController__timerUpdate", 
    "_GrinchController__updateEventBattlesSettings", 
    "fini", 
    "getAllSeasonsEndDate", 
    "getConfig", 
    "getModeSettings", 
    "getSquadConfig", 
    "getStartDate", 
    "getTimeTillNextBattlesStart", 
    "init", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "grinch.skeletons.battle_controller.IGrinchController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__checkForAvailabilityUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__dispatchEventStateNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getNotificationTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onPrbDispatcherCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__showNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__updateEventBattlesSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.grinch_controller.GrinchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.getAllSeasonsEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.GrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.getTimeTillNextBattlesStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillPrbHintTexts", 
    "_fillPrbImgs", 
    "getHintImagePath", 
    "getHintText", 
    "incrementIndexes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbHintTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbImgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.incrementIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.grinch_controller.ISystemMessages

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.PeriodType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.game_control.grinch_controller.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.grinch_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.grinch_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.WindowLayer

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

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.game_control.grinch_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### grinch.gui.game_control.grinch_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.grinch_controller.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### grinch.gui.game_control.grinch_controller.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.grinch_controller.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.isEndedEventNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.isFinishedNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.isStartEventNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.grinch_controller.setEndedEventNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.setFinishedNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.setStartEventNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.game_control.grinch_controller.showDefaultHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- grinch.gui.game_control.grinch_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SimpleNotifier - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._createSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._getHostList (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PeriodType - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.PeriodType._member_type_ (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getNotifications (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setManualData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._getValue (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setCounters (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getFavorites (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.clearCache (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getCounters (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setNotifications (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._readSection (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._readUserSection (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getFilter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.rebindKey (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.convert (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setFavorites (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setFilter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getManualData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings._setValue (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.game_control.grinch_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.update (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.clear (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.game_control.grinch_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.Configs - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Configs._member_type_ (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller.GrinchController - **INHERITS** -> grinch.skeletons.battle_controller.IGrinchController (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.fini (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__timerUpdate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getNotificationTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__updateEventBattlesSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.isBattlesPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.onLobbyInited (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onPrbDispatcherCreated (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.init (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__resetTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getModeSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getAllSeasonsEndDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_PROPERTY** -> grinch.gui.game_control.grinch_controller.GrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.selectMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__clear (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getTimeTillNextBattlesStart (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__dispatchEventStateNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__showNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__checkForAvailabilityUpdate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onServerSettingsChanged (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.EventStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.EventStates - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.EventStates._member_type_ (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.Notifiable - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Notifiable.startNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Notifiable.addNotificators (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Notifiable.clearNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Notifiable.stopNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.Notifiable.addNotificator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.game_control.grinch_controller.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller.GrinchConfig - **INHERITS** -> grinch.helpers.server_settings.GrinchConfig (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchConfig - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchConfig.asDict (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchConfig - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchConfig.defaults (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchConfig - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchConfig.replace (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintText (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintImagePath (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.incrementIndexes (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbImgs (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbHintTexts (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **DECLARES_PROPERTY** -> grinch.gui.game_control.grinch_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller - **IMPORTS** -> Event (Runtime module namespace reference)