# gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view
- **Objects:** 94
- **Updated:** 2026-12-02 11:02:21

## Objects

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/user_missions/user_missions_hub_container_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "MISSIONS_PAGE", 
    "MissionsEvent", 
    "QUESTS_ALIASES", 
    "R", 
    "TabId", 
    "USERMISSSIONS_ALIASES", 
    "UserMissionsEvent", 
    "UserMissionsHubContainerView", 
    "UserMissionsHubContainerViewMeta", 
    "absolute_import", 
    "backport", 
    "getLobbyStateMachine", 
    "hideMissionDetails", 
    "missions_group_packers", 
    "showMissionDetails", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MISSIONS_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

missions_page

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_ACTIVATE", 
    "ON_DEACTIVATE", 
    "ON_FILTER_CHANGED", 
    "ON_FILTER_CLOSED", 
    "ON_GROUPS_DATA_CHANGED", 
    "ON_TAB_CHANGED", 
    "PAGE_INVALIDATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.USERMISSSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "USER_MISSIONS_HUB_CONTENT_INJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_UserMissionsHubContainerView__filterApplied", 
    "_UserMissionsHubContainerView__onChangeContentLayout", 
    "_UserMissionsHubContainerView__onChangeTab", 
    "_UserMissionsHubContainerView__onFilterChanged", 
    "_UserMissionsHubContainerView__onFilterClosed", 
    "_UserMissionsHubContainerView__onShowTab", 
    "_UserMissionsHubContainerView__onTransitionToMission", 
    "_UserMissionsHubContainerView__showMission", 
    "_UserMissionsHubContainerView__updateFilterLabel", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "onClose", 
    "registerFlashComponent", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.UserMissionsHubContainerViewMeta.UserMissionsHubContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__filterApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeContentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onShowTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onTransitionToMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__showMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__updateFilterLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_blinkFilterCounterS", 
    "as_setBackgroundS", 
    "as_showFilterCounterS", 
    "as_updateCommonMissionsTabPositionS", 
    "as_updateCommonMissionsTabVisibilityS", 
    "onClose", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_blinkFilterCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_showFilterCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countText, isFilterApplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabPositionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posY, maxHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.hideMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.showMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID, groupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.USERMISSSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.TabId._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_showFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_blinkFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerViewMeta.as_updateCommonMissionsTabPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.MissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **INHERITS** -> gui.Scaleform.daapi.view.meta.UserMissionsHubContainerViewMeta.UserMissionsHubContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeContentLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__showMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onFilterClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onTransitionToMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onShowTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__onChangeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__updateFilterLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.UserMissionsHubContainerView._UserMissionsHubContainerView__filterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.user_missions_hub_container_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)