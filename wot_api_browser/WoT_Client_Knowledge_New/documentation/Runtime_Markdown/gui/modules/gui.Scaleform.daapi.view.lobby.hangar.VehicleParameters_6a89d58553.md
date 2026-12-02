# gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters
- **Objects:** 163
- **Updated:** 2026-12-02 11:01:25

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/VehicleParameters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "HANGAR_ALIASES", 
    "IItemsCache", 
    "PARAM_STATE", 
    "SimplifiedBarVO", 
    "SortableDAAPIDataProvider", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupParamsDataProvider", 
    "VehNoSkillsPreviewParamsDataProvider", 
    "VehParamsBaseGenerator", 
    "VehPostProgressionDataProvider", 
    "VehPreviewParamsDataProvider", 
    "VehicleParameters", 
    "VehicleParametersMeta", 
    "VehiclePreviewParameters", 
    "_PreviewVehParamsGenerator", 
    "_ProgressionVehParamsGenerator", 
    "_VehParamsDataProvider", 
    "_VehParamsGenerator", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getCommonParam", 
    "getParameters", 
    "getVehicleParameterText", 
    "isValidEmptyValue", 
    "params_helper", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.HANGAR_ALIASES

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

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.PARAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SimplifiedBarVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getComparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getComparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getExtraParams", 
    "_getHighlightType", 
    "_isExtraParamEnabled", 
    "_isHiddenBooster", 
    "_makeAdvancedParamVO", 
    "_makeExtraAdditionalBlock", 
    "_makeExtraParamVO", 
    "_makeLineSeparator", 
    "_makeSeparator", 
    "_makeSimpleParamBottomVO", 
    "_makeSimpleParamHeaderVO", 
    "getFormattedParams", 
    "processDiffParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._getExtraParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, groupName, diffParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._isHiddenBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, extraParamName, paramValue, installedBoosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeAdvancedParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeExtraAdditionalBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID, parentID, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeExtraParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeLineSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSimpleParamBottomVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSimpleParamHeaderVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, isOpen, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator.getFormattedParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator.processDiffParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getComparator", 
    "_getDiffComparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider._getDiffComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getComparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createDataProvider", 
    "_dispose", 
    "_getVehicleCache", 
    "_populate", 
    "_setDPUseAnimAndRebuild", 
    "onListScroll", 
    "onParamClick", 
    "rebuildParams", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleParametersMeta.VehicleParametersMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._getVehicleCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._setDPUseAnimAndRebuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.onListScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.onParamClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.rebuildParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getDPS", 
    "as_setIsParamsAnimatedS", 
    "onListScroll", 
    "onParamClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.as_setIsParamsAnimatedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isParamsAnimated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.onListScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.onParamClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createDataProvider", 
    "_dispose", 
    "_getVehicleCache", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._getVehicleCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAdvancedFormatters", 
    "_getSimplifiedValue", 
    "_makeSimpleParamBottomVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._getAdvancedFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._getSimplifiedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._makeSimpleParamBottomVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSimplifiedValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator._getSimplifiedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_buildSimplifiedList", 
    "_getComparator", 
    "_getDiffComparator", 
    "_getSimplifiedValue", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "rebuildList", 
    "refreshItem", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "setGroupsToShow", 
    "setUseAnim", 
    "useAnim"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._buildSimplifiedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getDiffComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getSimplifiedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.setGroupsToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.setUseAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.useAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AVERAGE_PARAMS", 
    "_AVERAGE_TOOLTIPS_MAP", 
    "_getAdvancedFormatters", 
    "_getAdvancedParamTooltip", 
    "_getExtraFormatters", 
    "_getSimplifiedValue", 
    "_isExtraParamEnabled", 
    "_makeAdvancedParamVO", 
    "_makeExtraAdditionalBlock", 
    "_makeExtraParamVO", 
    "_makeLineSeparator", 
    "_makeSeparator", 
    "_makeSimpleParamBottomVO", 
    "_makeSimpleParamHeaderVO", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getAdvancedFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getExtraFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getSimplifiedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeAdvancedParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeExtraAdditionalBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID, parentID, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeExtraParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeLineSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSimpleParamBottomVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSimpleParamHeaderVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, isOpen, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.getCommonParam

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.getParameters

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.getVehicleParameterText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.isValidEmptyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, paramValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider._getComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPostProgressionDataProvider._getDiffComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SimplifiedBarVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **INHERITS** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getExtraFormatters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._isExtraParamEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getAdvancedParamTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getAdvancedFormatters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._getSimplifiedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeExtraParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeLineSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator._makeExtraAdditionalBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleParametersMeta.VehicleParametersMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.onListScroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.rebuildParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters.onParamClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._getVehicleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters._setDPUseAnimAndRebuild (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator.processDiffParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._isHiddenBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._getHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._getExtraParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeExtraParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeLineSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator.getFormattedParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._makeExtraAdditionalBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehParamsBaseGenerator._isExtraParamEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider._getComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsGenerator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._getAdvancedFormatters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator._getSimplifiedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehPreviewParamsDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.TankSetupParamsDataProvider._getComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.setGroupsToShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._buildSimplifiedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.setUseAnim (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getDiffComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getSimplifiedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider._getComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.useAnim (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.as_setIsParamsAnimatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.onListScroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParametersMeta.onParamClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._getVehicleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehiclePreviewParameters._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._PreviewVehParamsGenerator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._ProgressionVehParamsGenerator._getSimplifiedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehNoSkillsPreviewParamsDataProvider._getComparator (Runtime class dictionary)