# gui.Scaleform.daapi.view.battle.epic.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.epic.minimap
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:43

## Objects

### gui.Scaleform.daapi.view.battle.epic.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "AAD", 
    "AccountSettings", 
    "ArenaVehiclesPlugin", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_MINIMAP_CONSTS", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CenteredPersonalEntriesPlugin", 
    "CommandMapping", 
    "DevelopmentRespawnEntriesPlugin", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_MINIMAP_HIT_AREA", 
    "EpicGlobalSettingsPlugin", 
    "EpicMinimapComponent", 
    "EpicMinimapMeta", 
    "EpicMinimapPingPlugin", 
    "EpicTeleportPlugin", 
    "FEEDBACK_EVENT_ID", 
    "GUI", 
    "GlobalSettingsPlugin", 
    "HeadquartersStatusEntriesPlugin", 
    "ID_TO_BASENAME", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "LAYER_NAMES", 
    "MINIMAP_SCALE_TYPES", 
    "MarkerType", 
    "Math", 
    "PROGRESS_CIRCLE_TYPE", 
    "PersonalEntriesPlugin", 
    "ProtectionZoneEntriesPlugin", 
    "RecoveringVehiclesPlugin", 
    "ReplyState", 
    "RespawningPersonalEntriesPlugin", 
    "SECTOR_STATE_ID", 
    "SectorBaseEntriesPlugin", 
    "SectorOverlayEntriesPlugin", 
    "SectorStatusEntriesPlugin", 
    "SimplePlugin", 
    "StepRepairPointEntriesPlugin", 
    "_ACTIONS", 
    "_C_NAME", 
    "_DOWN_SCALE", 
    "_EMinimapMouseKey", 
    "_EPIC_BASE_PING_RANGE", 
    "_EPIC_HQS", 
    "_EPIC_ICONS", 
    "_EPIC_PROTECTION_ZONE", 
    "_EPIC_TEAM_POINTS", 
    "_EPIC_ZONES", 
    "_FRONT_LINE_DEV_VISUALIZATION_SUPPORTED", 
    "_IS_COORDINATOR", 
    "_LOCATION_PING_RANGE", 
    "_MAX_BASE_SCALE", 
    "_METERS_IN_1X_ZOOM", 
    "_MINI_MINIMAP_HIGHLIGHT_PATH", 
    "_MINI_MINIMAP_SIZE", 
    "_MIN_BASE_SCALE", 
    "_MIN_RANGE_SCALE", 
    "_RESPAWN_VISUALIZATION_ENTRY_1", 
    "_RESPAWN_VISUALIZATION_ENTRY_2", 
    "_RESPAWN_VISUALIZATION_ENTRY_3", 
    "_S_NAME", 
    "_UP_SCALE", 
    "_ZOOM_MODE_MIN", 
    "_ZOOM_MODE_STEP", 
    "_ZOOM_MULTIPLIER_TEXT", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "common", 
    "decimal_round", 
    "dependency", 
    "getScaleformKey", 
    "logging", 
    "makeMousePositionToEpicWorldPosition", 
    "minimap_utils", 
    "old_div", 
    "os", 
    "plugins", 
    "settings", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.toVector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings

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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "_ArenaVehiclesPlugin__addEntryToPool", 
    "_ArenaVehiclesPlugin__aoiEstimateRadius", 
    "_ArenaVehiclesPlugin__aoiToFarCallbacksIDs", 
    "_ArenaVehiclesPlugin__canShowVehicleHp", 
    "_ArenaVehiclesPlugin__clearAoIToFarCallback", 
    "_ArenaVehiclesPlugin__clearDestroyCallback", 
    "_ArenaVehiclesPlugin__destroyCallbacksIDs", 
    "_ArenaVehiclesPlugin__destroyDuration", 
    "_ArenaVehiclesPlugin__flagHpMinimap", 
    "_ArenaVehiclesPlugin__flags", 
    "_ArenaVehiclesPlugin__getSpottedAnimation", 
    "_ArenaVehiclesPlugin__handleAoIToFarCallback", 
    "_ArenaVehiclesPlugin__handleDestroyCallback", 
    "_ArenaVehiclesPlugin__handleShowExtendedInfo", 
    "_ArenaVehiclesPlugin__isDestroyImmediately", 
    "_ArenaVehiclesPlugin__isObserver", 
    "_ArenaVehiclesPlugin__isSPG", 
    "_ArenaVehiclesPlugin__onMinimapVehicleAdded", 
    "_ArenaVehiclesPlugin__onMinimapVehicleRemoved", 
    "_ArenaVehiclesPlugin__onTeamChanged", 
    "_ArenaVehiclesPlugin__playSpottedSound", 
    "_ArenaVehiclesPlugin__playerVehicleID", 
    "_ArenaVehiclesPlugin__replayRegistrator", 
    "_ArenaVehiclesPlugin__setActive", 
    "_ArenaVehiclesPlugin__setAlive", 
    "_ArenaVehiclesPlugin__setAoIToFarCallback", 
    "_ArenaVehiclesPlugin__setDestroyCallback", 
    "_ArenaVehiclesPlugin__setDestroyed", 
    "_ArenaVehiclesPlugin__setGUILabel", 
    "_ArenaVehiclesPlugin__setLocationAndMatrix", 
    "_ArenaVehiclesPlugin__showDestroyEntries", 
    "_ArenaVehiclesPlugin__showFeatures", 
    "_ArenaVehiclesPlugin__showMinimapHP", 
    "_ArenaVehiclesPlugin__showVehicleHp", 
    "_ArenaVehiclesPlugin__switchToVehicle", 
    "_ArenaVehiclesPlugin__tempHealthStorage", 
    "_convertSettingToFeatures", 
    "_getDisplayedName", 
    "_getDisplayedVehicleClassTag", 
    "_getGuiPropsName", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSymbolName", 
    "_hideVehicle", 
    "_notifyVehicleAdded", 
    "_notifyVehicleRemoved", 
    "_onMinimapFeedbackReceived", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleHealthChanged", 
    "_setInAoI", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "_skipMarker", 
    "addVehicleInfo", 
    "getVehiclePosition", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "setSettings", 
    "setShowMinimapHP", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updatePositions", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
  ]
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, guiLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showHp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevCtrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, previous, settingsType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getSymbolName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._hideVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currH, maxH)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setInAoI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isInAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._skipMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_CHAT_COMMAND_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_MINIMAP_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MODE_ATTENTION_TO", 
    "MODE_GOING_THERE", 
    "SCENARIO_EVENT_ALERT", 
    "SCENARIO_EVENT_EFFECT", 
    "SET_POINT_NUMBER", 
    "SET_STATE", 
    "STATE_ACTIVE", 
    "STATE_ATTACK", 
    "STATE_DEFAULT", 
    "STATE_IDLE", 
    "STATE_NOT_ACTIVE", 
    "STATE_REPLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CONTROLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CenteredPersonalEntriesPlugin__centerMapBasedOnMode", 
    "_CenteredPersonalEntriesPlugin__mode", 
    "_CenteredPersonalEntriesPlugin__savedEntry", 
    "_getPostmortemCenterEntry", 
    "initControlMode", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DevelopmentRespawnEntriesPlugin__addRPEntry", 
    "_DevelopmentRespawnEntriesPlugin__markers", 
    "_DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frontlinePoints, attackerIntruder, defenderIntruder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_MINIMAP_HIT_AREA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

210

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_EpicMinimapComponent__calculateRangeScale", 
    "_EpicMinimapComponent__onSettingsApplied", 
    "_EpicMinimapComponent__settingsCore", 
    "_EpicMinimapComponent__updateMapShortcutLabel", 
    "_EpicMinimapComponent__zoomText", 
    "_createFlashComponent", 
    "_dispose", 
    "_getMaxZoomMode", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "changeMinimapZoom", 
    "getCenterPosition", 
    "getPositionOfEntry", 
    "getRangeScale", 
    "getVisualBounds", 
    "getZoomMode", 
    "onZoomModeChanged", 
    "setEntryParameters", 
    "setMinimapCenterEntry", 
    "updateSectorStates", 
    "updateZoomMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapShortcutKeyCodeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, modeText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_updateSectorStateStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.onZoomModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, change)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EpicMinimapPingPlugin__getNearestBaseForPosition", 
    "_EpicMinimapPingPlugin__getNearestHQForPosition", 
    "_EpicMinimapPingPlugin__make3DPingHQ", 
    "_EpicMinimapPingPlugin__onSectorBaseAdded", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_onPlayerMissionUpdated", 
    "_processCommandByPosition", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickPos, range_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickPos, range_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, bases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getIdByBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._onPlayerMissionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._processCommandByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HeadquartersStatusEntriesPlugin__addHQEntry", 
    "_HeadquartersStatusEntriesPlugin__hasActiveCommit", 
    "_HeadquartersStatusEntriesPlugin__hqsDict", 
    "_HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged", 
    "_HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__onRemoveCommandReceived", 
    "_HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__symbolAlly", 
    "_HeadquartersStatusEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, hqId, duration, cmdName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.MINIMAP_SCALE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.PROGRESS_CIRCLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "_PersonalEntriesPlugin__addDrawRangeCircle", 
    "_PersonalEntriesPlugin__addMaxViewRangeCircle", 
    "_PersonalEntriesPlugin__addMinSpottingRangeCircle", 
    "_PersonalEntriesPlugin__addViewRangeCircle", 
    "_PersonalEntriesPlugin__animationID", 
    "_PersonalEntriesPlugin__cameraID", 
    "_PersonalEntriesPlugin__cameraIDs", 
    "_PersonalEntriesPlugin__circlesID", 
    "_PersonalEntriesPlugin__circlesVisibilityState", 
    "_PersonalEntriesPlugin__clearYawLimit", 
    "_PersonalEntriesPlugin__createCameraEntries", 
    "_PersonalEntriesPlugin__deadPointID", 
    "_PersonalEntriesPlugin__defaultViewRangeCircleSize", 
    "_PersonalEntriesPlugin__hideDirectionLine", 
    "_PersonalEntriesPlugin__isAlive", 
    "_PersonalEntriesPlugin__isAwaitingRespawn", 
    "_PersonalEntriesPlugin__isObserver", 
    "_PersonalEntriesPlugin__killerVehicleID", 
    "_PersonalEntriesPlugin__onKillerVisionEnter", 
    "_PersonalEntriesPlugin__onKillerVisionExit", 
    "_PersonalEntriesPlugin__onMinimapFeedbackReceived", 
    "_PersonalEntriesPlugin__onPostMortemSwitched", 
    "_PersonalEntriesPlugin__onRespawnBaseMoving", 
    "_PersonalEntriesPlugin__playerVehicleID", 
    "_PersonalEntriesPlugin__removeAllCircles", 
    "_PersonalEntriesPlugin__removeDrawRangeCircle", 
    "_PersonalEntriesPlugin__removeMaxViewRangeCircle", 
    "_PersonalEntriesPlugin__removeMinSpottingRangeCircle", 
    "_PersonalEntriesPlugin__removeViewRangeCircle", 
    "_PersonalEntriesPlugin__setupYawLimit", 
    "_PersonalEntriesPlugin__showDirectionLine", 
    "_PersonalEntriesPlugin__updateCameraEntries", 
    "_PersonalEntriesPlugin__updateViewPointEntry", 
    "_PersonalEntriesPlugin__updateViewRangeCircle", 
    "_PersonalEntriesPlugin__viewPointID", 
    "_PersonalEntriesPlugin__yawLimits", 
    "_calcCircularVisionRadius", 
    "_canShowDirectionLine", 
    "_canShowDrawRangeCircle", 
    "_canShowMaxViewRangeCircle", 
    "_canShowMinSpottingRangeCircle", 
    "_canShowViewRangeCircle", 
    "_enableCameraEntryInCtrlMode", 
    "_getAnimationID", 
    "_getCameraIDs", 
    "_getDeadPointID", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSelectedCameraID", 
    "_getViewPointID", 
    "_getViewRangeCirclesID", 
    "_getViewRangeRadius", 
    "_hideMarkup", 
    "_invalidateMarkup", 
    "_isAlive", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_updateCirlcesState", 
    "_updateDeadPointEntry", 
    "_updateDirectionLine", 
    "_updateYawLimits", 
    "clearCamera", 
    "initControlMode", 
    "setDefaultViewRangeCircleSize", 
    "setSettings", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addDrawRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMaxViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMinSpottingRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__clearYawLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__createCameraEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *modes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__hideDirectionLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeAllCircles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeDrawRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMaxViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMinSpottingRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__setupYawLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__showDirectionLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateCameraEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewPointEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._calcCircularVisionRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDirectionLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDrawRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMaxViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMinSpottingRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowViewRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._enableCameraEntryInCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getAnimationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getCameraIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getDeadPointID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getSelectedCameraID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewPointID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeCirclesID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._hideMarkup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._invalidateMarkup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateCirlcesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDeadPointEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDirectionLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.clearCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setDefaultViewRangeCircleSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ProtectionZoneEntriesPlugin__addProtectionZoneEntry", 
    "_ProtectionZoneEntriesPlugin__onProtZoneAdded", 
    "_ProtectionZoneEntriesPlugin__personalTeam", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SectorBaseEntriesPlugin__addPointEntry", 
    "_SectorBaseEntriesPlugin__hasActiveCommit", 
    "_SectorBaseEntriesPlugin__markerIDs", 
    "_SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived", 
    "_SectorBaseEntriesPlugin__onRemoveCommandReceived", 
    "_SectorBaseEntriesPlugin__onReplyFeedbackReceived", 
    "_SectorBaseEntriesPlugin__onSectorBaseAdded", 
    "_SectorBaseEntriesPlugin__onSectorBaseCaptured", 
    "_SectorBaseEntriesPlugin__onSectorBasePointsUpdate", 
    "_SectorBaseEntriesPlugin__personalTeam", 
    "_SectorBaseEntriesPlugin__symbolAlly", 
    "_SectorBaseEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, commandID, markerType, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SectorOverlayEntriesPlugin__onOverlayTriggered", 
    "_SectorOverlayEntriesPlugin__onRespawnVisibility", 
    "_onPlayerSectorGroupChanged", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SectorStatusEntriesPlugin__addZoneEntry", 
    "_SectorStatusEntriesPlugin__onSectorGroupUpdated", 
    "_SectorStatusEntriesPlugin__personalTeam", 
    "_onPlayerSectorGroupChanged", 
    "_posDict", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId, state, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArcadeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArtyMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInFreeCamMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInPostmortemMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInRespawnDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInStrategicMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInVideoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_StepRepairPointEntriesPlugin__addRPEntry", 
    "_StepRepairPointEntriesPlugin__onCircleStatusChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointAdded", 
    "_StepRepairPointEntriesPlugin__ptDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, pointId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._C_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._DOWN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.45

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "KEY_MBL", 
    "KEY_MBM", 
    "KEY_MBR", 
    "KEY_M_1", 
    "KEY_M_2", 
    "KEY_M_3", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_BASE_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

145

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_HQS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hqs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_ICONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

icons

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_PROTECTION_ZONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

landingZone

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_TEAM_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_ZONES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

zones

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._FRONT_LINE_DEV_VISUALIZATION_SUPPORTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._IS_COORDINATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._LOCATION_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MAX_BASE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._METERS_IN_1X_ZOOM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MINI_MINIMAP_HIGHLIGHT_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_level0.root.view.main.minimap.mapShortcutLabel.sectorOverview.mmapAreaHighlight

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MINI_MINIMAP_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

46

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MIN_BASE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MIN_RANGE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._S_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._UP_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MODE_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MODE_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MULTIPLIER_TEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

x

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._logger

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

### gui.Scaleform.daapi.view.battle.epic.minimap.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.epic.minimap.getScaleformKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bigworldKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.epic.minimap.makeMousePositionToEpicWorldPosition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.epic.minimap.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.epic.minimap.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_MINIMAP_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AAD.toVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateCameraEntries (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._hideMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__hideDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__createCameraEntries (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__setupYawLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getSelectedCameraID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setDefaultViewRangeCircleSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewPointID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getPlayerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateYawLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__showDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._calcCircularVisionRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getCameraIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeAllCircles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getAnimationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__clearYawLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.clearCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getDeadPointID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDeadPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeCirclesID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.getActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInVideoMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArtyMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._S_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PROGRESS_CIRCLE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.MINIMAP_SCALE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap._C_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateSectorStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setEntryParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getVisualBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__calculateRangeScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._getMaxZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.changeMinimapZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__zoomText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getPositionOfEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getRangeScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setMinimapCenterEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__onSettingsApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__updateMapShortcutLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getCenterPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._saveSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleRepeatKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleMinimapCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._AccountSettingsClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__updateAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__setSizeByStep (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._changeSizeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ReplyState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ReplyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.ReplyState._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap - **IMPORTS** -> os (Runtime module namespace reference)