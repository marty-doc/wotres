# gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover
- **Objects:** 83
- **Updated:** 2026-12-02 11:01:39

## Objects

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_filter_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "HIDE_DONE", 
    "HIDE_UNAVAILABLE", 
    "MISSIONS_PAGE", 
    "MissionsEvent", 
    "MissionsFilterPopoverView", 
    "MissionsFilterPopoverViewMeta", 
    "QUESTS", 
    "_ms", 
    "absolute_import", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.HIDE_DONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hideDone

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.HIDE_UNAVAILABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hideUnavailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MISSIONS_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

missions_page

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsEvent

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MissionsFilterPopoverView__getInitialVO", 
    "_dispose", 
    "_populate", 
    "changeFilter", 
    "setDefaultFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._MissionsFilterPopoverView__getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hideUnavailable, hideDone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView.setDefaultFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_enableDefaultBtnS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "changeFilter", 
    "setDefaultFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hideUnavailable, hideDone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.setDefaultFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverView._MissionsFilterPopoverView__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_filter_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)