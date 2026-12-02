# gui.game_control.restore_contoller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.restore_contoller
- **Objects:** 106
- **Updated:** 2026-12-02 11:05:29

## Objects

### gui.game_control.restore_contoller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/restore_contoller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "DEFAULT_MAX_TANKMEN_BUFFER_LENGTH", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRestoreController", 
    "IntCDProtectionRequestCriteria", 
    "LAST_RESTORE_NOTIFICATION", 
    "MONEY_UNDEFINED", 
    "Notifiable", 
    "PeriodicNotifier", 
    "RestoreController", 
    "SystemMessages", 
    "_doRestoreFilter", 
    "_hasLimitedRestore", 
    "absolute_import", 
    "dependency", 
    "getTankmenRestoreInfo", 
    "itemgetter", 
    "operator", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.game_control.restore_contoller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.game_control.restore_contoller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.restore_contoller.DEFAULT_MAX_TANKMEN_BUFFER_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.game_control.restore_contoller.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.IntCDProtectionRequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

**Additional Topics:** Armor and Protection, Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.restore_contoller.LAST_RESTORE_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastRestoreNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.Notifiable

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

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Timers and Scheduling

### gui.game_control.restore_contoller.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.PeriodicNotifier"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases, Timers and Scheduling

### gui.game_control.restore_contoller.RestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_RestoreController__checkLimitedRestoreNotification", 
    "_RestoreController__clearRestoreTimeNotifyCallback", 
    "_RestoreController__getClosestTankmanUpdateTime", 
    "_RestoreController__notifyRestoreTime", 
    "_RestoreController__startRestoreTimeNotifyCallback", 
    "_RestoreController__updateTankmenList", 
    "_stop", 
    "_update", 
    "fini", 
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "init", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRestoreController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController._RestoreController__checkLimitedRestoreNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.game_control.restore_contoller.RestoreController._RestoreController__clearRestoreTimeNotifyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.restore_contoller.RestoreController._RestoreController__getClosestTankmanUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController._RestoreController__notifyRestoreTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController._RestoreController__startRestoreTimeNotifyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.restore_contoller.RestoreController._RestoreController__updateTankmenList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, invalidItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.RestoreController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller.RestoreController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.restore_contoller._doRestoreFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller._hasLimitedRestore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_control.restore_contoller.getTankmenRestoreInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.restore_contoller.itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model, Store and Purchases

## Relationships

- gui.game_control.restore_contoller - **IMPORTS** -> time (Runtime module namespace reference)
- gui.game_control.restore_contoller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.restore_contoller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.restore_contoller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.restore_contoller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.restore_contoller.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.restore_contoller.PeriodicNotifier - **DECLARES_METHOD** -> gui.game_control.restore_contoller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.restore_contoller - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.game_control.restore_contoller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.restore_contoller.IntCDProtectionRequestCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.game_control.restore_contoller.RestoreController - **INHERITS** -> skeletons.gui.game_control.IRestoreController (Runtime class __bases__)
- gui.game_control.restore_contoller.RestoreController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._update (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__clearRestoreTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._stop (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__notifyRestoreTime (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__getClosestTankmanUpdateTime (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.fini (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.onConnected (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.onLobbyInited (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__checkLimitedRestoreNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.onDisconnected (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__startRestoreTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.init (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.RestoreController._RestoreController__updateTankmenList (Runtime class dictionary)
- gui.game_control.restore_contoller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.restore_contoller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.restore_contoller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.restore_contoller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.restore_contoller.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller.Notifiable - **DECLARES_METHOD** -> gui.game_control.restore_contoller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable - **DECLARES_METHOD** -> gui.game_control.restore_contoller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable - **DECLARES_METHOD** -> gui.game_control.restore_contoller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable - **DECLARES_METHOD** -> gui.game_control.restore_contoller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable - **DECLARES_METHOD** -> gui.game_control.restore_contoller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.restore_contoller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.restore_contoller.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.restore_contoller.IRestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController - **DECLARES_METHOD** -> gui.game_control.restore_contoller.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)