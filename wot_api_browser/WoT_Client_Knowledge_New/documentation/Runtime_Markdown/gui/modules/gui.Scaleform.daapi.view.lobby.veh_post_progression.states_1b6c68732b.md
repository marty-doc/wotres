# gui.Scaleform.daapi.view.lobby.veh_post_progression.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.veh_post_progression.states
- **Objects:** 95
- **Updated:** 2026-12-02 11:02:22

## Objects

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "BECOME_ELITE_VEHICLES_WATCHED", 
    "LobbyStateDescription", 
    "R", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "VIEW_ALIAS", 
    "VehiclePostProgressionCmpState", 
    "VehiclePostProgressionState", 
    "ViewKey", 
    "ViewLobbyState", 
    "absolute_import", 
    "backport", 
    "getPostProgressionInfoWindowProc", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.BECOME_ELITE_VEHICLES_WATCHED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

becomeEliteWatched

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.R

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.getPostProgressionInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VehiclePostProgressionCmpState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.states.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)