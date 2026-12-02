# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller
- **Objects:** 51
- **Updated:** 2026-12-02 11:01:54

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "DEFAULT_CORE_SETTINGS", 
    "Event", 
    "IItemsCache", 
    "ISettingsCore", 
    "MAX_STATS", 
    "SESSION_STATS", 
    "SessionStatsSettingsController", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.MAX_STATS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getAccountEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getCommonBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEconomicBlockView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getVehiclesEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettingsController__updateSettingsCache", 
    "getDefaultSettings", 
    "getSettings", 
    "itemsCache", 
    "setCurrentTab", 
    "setDefaultSettings", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "validateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.validateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller._logger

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

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.confirmChanges (Runtime class dictionary)