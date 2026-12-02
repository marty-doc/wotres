# gui.game_control.blueprints_convert_sale_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.blueprints_convert_sale_controller
- **Objects:** 175
- **Updated:** 2026-12-02 11:05:13

## Objects

### gui.game_control.blueprints_convert_sale_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/blueprints_convert_sale_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "BCSActionState", 
    "BLUEPRINTS_CONVERT_SALE_STARTED_SEEN", 
    "BlueprintsConvertSaleController", 
    "Enum", 
    "IBlueprintsConvertSaleController", 
    "IEventsCache", 
    "ILobbyContext", 
    "ISystemMessages", 
    "SCH_CLIENT_MSG_TYPE", 
    "_ACTION_POSTFIX", 
    "absolute_import", 
    "dependency", 
    "isPlayerAccount"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.AccountSettings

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

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.blueprints_convert_sale_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blueprints_convert_sale_controller.BCSActionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "END", 
    "PAUSED", 
    "RESTORE", 
    "STARTED", 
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

### gui.game_control.blueprints_convert_sale_controller.BCSActionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BCSActionState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BLUEPRINTS_CONVERT_SALE_STARTED_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bcsStartedSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BlueprintsConvertSaleController__onEventsCacheSyncCompleted", 
    "_BlueprintsConvertSaleController__onSettingsChanged", 
    "_BlueprintsConvertSaleController__showNotification", 
    "_BlueprintsConvertSaleController__stop", 
    "_BlueprintsConvertSaleController__updateActionState", 
    "_eventsCache", 
    "_isEnabled", 
    "_lobbyContext", 
    "_systemMessages", 
    "fini", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlueprintsConvertSaleController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__onEventsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__showNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__updateActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.IBlueprintsConvertSaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext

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

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages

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

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.blueprints_convert_sale_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blueprints_convert_sale_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.blueprints_convert_sale_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller._ACTION_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_BCS

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blueprints_convert_sale_controller.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_control.blueprints_convert_sale_controller.BCSActionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.BCSActionState - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BCSActionState._member_type_ (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.Enum - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.Enum - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **INHERITS** -> skeletons.gui.game_control.IBlueprintsConvertSaleController (Runtime class __bases__)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__updateActionState (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__stop (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.fini (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onDisconnected (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController - **DECLARES_METHOD** -> gui.game_control.blueprints_convert_sale_controller.BlueprintsConvertSaleController._BlueprintsConvertSaleController__showNotification (Runtime class dictionary)
- gui.game_control.blueprints_convert_sale_controller.IBlueprintsConvertSaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)