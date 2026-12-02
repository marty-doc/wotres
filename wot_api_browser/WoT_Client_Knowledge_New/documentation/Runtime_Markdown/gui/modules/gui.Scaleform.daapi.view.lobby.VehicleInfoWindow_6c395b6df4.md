# gui.Scaleform.daapi.view.lobby.VehicleInfoWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.VehicleInfoWindow
- **Objects:** 226
- **Updated:** 2026-12-02 11:01:03

## Objects

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/VehicleInfoWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AUTO_RELOAD_PROP_NAME", 
    "AVG_DAMAGE_PER_SECOND", 
    "AccountSettings", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IVehicleComparisonBasket", 
    "ItemsActionsFactory", 
    "LOG_ERROR", 
    "MENU", 
    "NATION_CHANGE_VIEWED", 
    "NO_CREW_SKIN_ID", 
    "R", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHOT_DISPERSION_ANGLE", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_RELOAD_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "VehicleInfoMeta", 
    "VehicleInfoWindow", 
    "_Highlight", 
    "_highlightsMap", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "getChangeNationTooltip", 
    "getRoleTextWithLabel", 
    "getRoleUserName", 
    "i18n", 
    "iterVehTypeCDsInNationGroup", 
    "lzip", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AVG_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

avgDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.NATION_CHANGE_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nation_change_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.R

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

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationReuseAndDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ROCKET_ACCELERATION_SPEED_LIMITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationSpeedLimits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TURBOSHAFT_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TWIN_GUN_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunSwitchFireModeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.TWIN_GUN_TOP_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunTopSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addToCompare", 
    "as_setChangeNationButtonDataS", 
    "as_setCompareButtonDataS", 
    "as_setVehicleInfoS", 
    "changeNation", 
    "getVehicleInfo", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.addToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setChangeNationButtonDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setCompareButtonDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setVehicleInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.changeNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleInfoWindow__OVERRIDED_PARAM_NAMES", 
    "_VehicleInfoWindow__onVehCompareBasketChanged", 
    "_VehicleInfoWindow__packParams", 
    "_VehicleInfoWindow__updateChangeNationButtonState", 
    "_VehicleInfoWindow__updateCompareButtonState", 
    "_VehicleInfoWindow__updateNationChangeBtn", 
    "_comparisonBasket", 
    "_dispose", 
    "_itemsCache", 
    "_lobbyContext", 
    "_populate", 
    "_settingsCore", 
    "addToCompare", 
    "changeNation", 
    "getVehicleInfo", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleInfoMeta.VehicleInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__onVehCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__packParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateChangeNationButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateCompareButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateNationChangeBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.addToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.changeNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow._Highlight

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Highlight__checker", 
    "_Highlight__highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow._highlightsMap

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.getChangeNationTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.getRoleTextWithLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.getRoleUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleInfoMeta.VehicleInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateCompareButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.changeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateNationChangeBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__packParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__onVehCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoWindow._VehicleInfoWindow__updateChangeNationButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setCompareButtonDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.changeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setVehicleInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.VehicleInfoMeta.as_setChangeNationButtonDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.VehicleInfoWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow._Highlight - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VehicleInfoWindow - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)