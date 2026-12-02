# gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow
- **Objects:** 197
- **Updated:** 2026-12-02 11:01:17

## Objects

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/cyberSport/RosterSlotSettingsWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "CSRosterSlotSettingsWindow", 
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "IItemsCache", 
    "RANGE_SELECTOR_TAB_ID", 
    "REQ_CRITERIA", 
    "RosterSlotSettingsWindow", 
    "RosterSlotSettingsWindowMeta", 
    "TAB_DATA_MAP", 
    "TAB_ORDER", 
    "TOOLTIPS", 
    "VEHICLE_SELECTOR_TAB_ID", 
    "VehicleSelectorBase", 
    "absolute_import", 
    "dependency", 
    "icons", 
    "iterVehTypeCDsInNationGroup", 
    "makeFiltersVO", 
    "makeVehicleBasicVO", 
    "makeVehicleVO", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CSRosterSlotSettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "APPLY_SLOT_SETTINGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 235, 
  "attribute_names": [
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTSELECTED", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTVALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_VALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_TITLE", 
    "BUTTON_CHOOSEVEHICLES_SELECTED", 
    "BUTTON_MEDALLION_ADDSLOTSETTINGS", 
    "BUTTON_MEDALLION_AVAILABLEQUANTITY", 
    "BUTTON_MEDALLION_CHOOSEVEHICLE", 
    "CSANIMATION_APPLYBTN_LABEL", 
    "CSANIMATION_DESCRIPTION", 
    "CSANIMATION_HEADER", 
    "INTROVIEW_LEFTBLOCK_BTNLABEL", 
    "INTROVIEW_LEFTBLOCK_DESCR", 
    "INTROVIEW_LEFTBLOCK_HEADER", 
    "INTROVIEW_RIGHTBLOCK_BTNLABEL", 
    "INTROVIEW_RIGHTBLOCK_DESCR", 
    "INTROVIEW_RIGHTBLOCK_HEADER", 
    "INVITESANDREQUESTSWINDOW_ACCEPTED", 
    "INVITESANDREQUESTSWINDOW_CANCELLED", 
    "INVITESANDREQUESTSWINDOW_OFFICERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_ONLYINVITESCHECKBOX", 
    "INVITESANDREQUESTSWINDOW_OWNERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_PLAYERNAME", 
    "INVITESANDREQUESTSWINDOW_REJECTED", 
    "INVITESANDREQUESTSWINDOW_STATUS", 
    "INVITESANDREQUESTSWINDOW_TITLE", 
    "INVITESANDREQUESTSWINDOW_WINDOWTITLE", 
    "RALLYINFO_PROFILEBTN_LABEL", 
    "RESPAWN_CHATHEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_HEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_NOTREADY", 
    "RESPAWN_ENEMYTEAMSTATUS_READY", 
    "RESPAWN_FIGHT_LABEL", 
    "RESPAWN_FIGHT_STATUS_COMMANDER", 
    "RESPAWN_FIGHT_STATUS_PRIVATE", 
    "RESPAWN_STATUS_INFO", 
    "RESPAWN_STATUS_READY", 
    "RESPAWN_STATUS_WARNING", 
    "RESPAWN_TEAM_POINTS", 
    "RESPAWN_TEAM_TEAMMEMBERS", 
    "RESPAWN_TEAM_TEAMVEHICLESSTUB", 
    "SELECTEDFORMATION_JOINUNITSECTION_HEADER", 
    "SQUADWINDOW_WAITINGFORBATTLE", 
    "STATICFORMATIONSTATSVIEW_SEASONFILTER", 
    "TEXTLOADING_LOADING", 
    "UNITVIEW_HEADER", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CANCELLBL", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXSECONDS", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_MAINTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CANCELLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_MAINTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CANCELLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CXTDNMMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMYRESPAWN_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMY_MAINTEXT", 
    "WINDOW_AUTOSEARCH_WAITINGPLAYERS_MAINTEXT", 
    "WINDOW_BACKBTNLBL", 
    "WINDOW_INTRO_AUTO_BTN", 
    "WINDOW_INTRO_AUTO_BTNLBL", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_DISABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_ENABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_TITLE", 
    "WINDOW_INTRO_AUTO_DESCRIPTION", 
    "WINDOW_INTRO_AUTO_TITLE", 
    "WINDOW_INTRO_AUTO_VEHICLELBL", 
    "WINDOW_INTRO_CREATE_BTN_ADDPLAYERS", 
    "WINDOW_INTRO_CREATE_BTN_ASSEMBLETEAM", 
    "WINDOW_INTRO_CREATE_BTN_JOINTEAM", 
    "WINDOW_INTRO_CREATE_BTN_LOOK", 
    "WINDOW_INTRO_CREATE_BTN_PRIVATE_SEESTAFF", 
    "WINDOW_INTRO_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_BTN", 
    "WINDOW_INTRO_SEARCH_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_TITLE", 
    "WINDOW_INTRO_TEAM_DESCRIPTION_CREATEBATTLEROOM", 
    "WINDOW_INTRO_TITLE", 
    "WINDOW_INTRO_UNAVAILABLEWAITING", 
    "WINDOW_ROSTERSLOTSETTINGS_BOTTOMRESULT", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_RANGE", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_VEHICLE", 
    "WINDOW_ROSTERSLOTSETTINGS_TITLE", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_CANCELBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_HEADERTEXT", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_NATIONFIELDSET", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_SUBMITBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLELEVEL", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLETYPE", 
    "WINDOW_STATICRALLYINFO_CANCELBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOINBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOININFO_ALREADYJOINED", 
    "WINDOW_STATICRALLYINFO_JOININFO_APPLICATIONCOOLDOWN", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESS", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESSOTHER", 
    "WINDOW_STATICRALLYINFO_JOININFO_JOIN", 
    "WINDOW_STATICRALLYINFO_LADDERINFO", 
    "WINDOW_STATICRALLYINFO_NOAWARDS", 
    "WINDOW_STATICRALLYINFO_NORALLYSELECTED", 
    "WINDOW_STATICRALLYINFO_STATICRALLY_STATSWINSPERCENT", 
    "WINDOW_STATICRALLYINFO_STATSBATTLESCOUNT", 
    "WINDOW_TITLE", 
    "WINDOW_UNITLISTVIEW_CREATE_BTN", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_COMMON", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_MEMBER", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_MEMBER", 
    "WINDOW_UNITLISTVIEW_FOUNDTEAMSDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOITEMS", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_BTN", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOUNITSELECTED", 
    "WINDOW_UNITLISTVIEW_REFRESHLIST", 
    "WINDOW_UNITLISTVIEW_RENDERER_NEXT", 
    "WINDOW_UNITLISTVIEW_RENDERER_PREVIOUS", 
    "WINDOW_UNITLISTVIEW_RENDERER_REQUIREDVEHICLES", 
    "WINDOW_UNITLISTVIEW_RENDERER_SHOWMORE", 
    "WINDOW_UNITLISTVIEW_SELECTEDTEAM", 
    "WINDOW_UNITLISTVIEW_SORT_LABEL", 
    "WINDOW_UNITLISTVIEW_TEAM", 
    "WINDOW_UNITLISTVIEW_TEAMDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_TITLE", 
    "WINDOW_UNITLISTVIEW_VEHICLES", 
    "WINDOW_UNIT_APPLYSLOTSSETTINGS", 
    "WINDOW_UNIT_AUTORECRUIT", 
    "WINDOW_UNIT_CANCELSLOTSETTINGS", 
    "WINDOW_UNIT_CANDIDATES", 
    "WINDOW_UNIT_CANDIDATES_LEGIONARIES", 
    "WINDOW_UNIT_CANDIDATES_TEAM", 
    "WINDOW_UNIT_CHAT", 
    "WINDOW_UNIT_CLOSEROOM", 
    "WINDOW_UNIT_DESCRIPTION", 
    "WINDOW_UNIT_DESCRIPTIONDEFAULT", 
    "WINDOW_UNIT_FIGHT", 
    "WINDOW_UNIT_INVITEFRIEND", 
    "WINDOW_UNIT_LEAVE", 
    "WINDOW_UNIT_LOCKSLOT", 
    "WINDOW_UNIT_MESSAGE_CANDIDATE", 
    "WINDOW_UNIT_MESSAGE_CURFEW", 
    "WINDOW_UNIT_MESSAGE_FALLOUTGROUPNOTREADY", 
    "WINDOW_UNIT_MESSAGE_FALLOUTLEVEL", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_LEVELRANGE", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_REQUIREDLEVEL", 
    "WINDOW_UNIT_MESSAGE_FORTIFICATIONNOTAVAILABLE", 
    "WINDOW_UNIT_MESSAGE_GETNOTREADY", 
    "WINDOW_UNIT_MESSAGE_GETREADY", 
    "WINDOW_UNIT_MESSAGE_HAS_FROZEN_VEHICLES", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERY", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYBATTLE", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYSORTIE", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_ENUM", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_UNRESOLVED", 
    "WINDOW_UNIT_MESSAGE_IN_PLAYERS_MATCHING", 
    "WINDOW_UNIT_MESSAGE_LEVEL", 
    "WINDOW_UNIT_MESSAGE_MAINTENANCE", 
    "WINDOW_UNIT_MESSAGE_MINSLOTS", 
    "WINDOW_UNIT_MESSAGE_PLAY_LIMITS_IS_ACTIVE", 
    "WINDOW_UNIT_MESSAGE_PREVIEWVEHICLEISPRESENT", 
    "WINDOW_UNIT_MESSAGE_READY", 
    "WINDOW_UNIT_MESSAGE_SQUADINBATTLE", 
    "WINDOW_UNIT_MESSAGE_TAKESLOTINROSTER", 
    "WINDOW_UNIT_MESSAGE_UNITISFULL", 
    "WINDOW_UNIT_MESSAGE_UNITISLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_BROKEN", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_CREWNOTFULL", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ISINBATTLE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_NOTENOUGHVEHICLES", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_RENTISOVER", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ROTATIONGROUPLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGMODE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGUNITDATA", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTSELECTED", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALID", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALIDFOREVENT", 
    "WINDOW_UNIT_MESSAGE_WAITCOMMANDER", 
    "WINDOW_UNIT_MESSAGE_WAITING", 
    "WINDOW_UNIT_NOTREADY", 
    "WINDOW_UNIT_OPENROOM", 
    "WINDOW_UNIT_RANGEVALUE", 
    "WINDOW_UNIT_READY", 
    "WINDOW_UNIT_ROSTERSETTINGSVIEW_OR", 
    "WINDOW_UNIT_SLOTHEADERTEXT", 
    "WINDOW_UNIT_SLOTSECONDTEXT", 
    "WINDOW_UNIT_SLOT_BATTLEROYALE", 
    "WINDOW_UNIT_SLOT_EMPTYSLOT", 
    "WINDOW_UNIT_SLOT_FREEZED", 
    "WINDOW_UNIT_SLOT_LOCKED", 
    "WINDOW_UNIT_SLOT_NOTALLOWED", 
    "WINDOW_UNIT_SLOT_NOTAVAILABLE", 
    "WINDOW_UNIT_SLOT_REQUIRED", 
    "WINDOW_UNIT_SLOT_TAKEPLACE", 
    "WINDOW_UNIT_TEAM", 
    "WINDOW_UNIT_TEAMMEMBERS", 
    "WINDOW_UNIT_TEAMPOINTS", 
    "WINDOW_UNIT_TEAMVEHICLES", 
    "WINDOW_UNIT_TEAMVEHICLESLBL", 
    "WINDOW_UNIT_TEAMVEHICLESSTUB", 
    "WINDOW_UNIT_UNITLISTVIEW_CAPTAIN", 
    "WINDOW_UNIT_UNITLISTVIEW_CLUBNAME", 
    "WINDOW_UNIT_UNITLISTVIEW_COMMANDER", 
    "WINDOW_UNIT_UNITLISTVIEW_DESCRIPTION", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONDOWN", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONUP", 
    "WINDOW_UNIT_UNITLISTVIEW_PLAYERS", 
    "WINDOW_UNIT_UNITNAME", 
    "WINDOW_UNIT_UNLOCKSLOT", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_CANCEL", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_SELECT", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALLLEVELS", 
    "WINDOW_VEHICLESELECTOR_FILTERS_LEVEL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_MATCHES", 
    "WINDOW_VEHICLESELECTOR_INFO_INTRO", 
    "WINDOW_VEHICLESELECTOR_INFO_RESPAWN", 
    "WINDOW_VEHICLESELECTOR_INFO_SEARCH", 
    "WINDOW_VEHICLESELECTOR_INFO_UNIT", 
    "WINDOW_VEHICLESELECTOR_TITLE", 
    "window_unit_message_invalidlevelerror"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT.window_unit_message_invalidlevelerror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBER_SPORT_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RANGE_SELECTOR_TAB_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rangeSelectorTab

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_RosterSlotSettingsWindow__addAditionalSlot", 
    "_RosterSlotSettingsWindow__convertLevelsRange", 
    "_RosterSlotSettingsWindow__getSlotsSettings", 
    "_RosterSlotSettingsWindow__makeInitialSlotData", 
    "_RosterSlotSettingsWindow__packStaticData", 
    "_RosterSlotSettingsWindow__packTabsData", 
    "_RosterSlotSettingsWindow__setSelection", 
    "_dispose", 
    "_makeVehicleVOAction", 
    "_populate", 
    "cancelButtonHandler", 
    "itemsCache", 
    "onFiltersUpdate", 
    "onWindowClose", 
    "requestVehicleFilters", 
    "setLimits", 
    "submitButtonHandler", 
    "updateData", 
    "updateSlots"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RosterSlotSettingsWindowMeta.RosterSlotSettingsWindowMeta", 
    "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__addAditionalSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotSettins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__convertLevelsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__getSlotsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__makeInitialSlotData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotSetting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__packStaticData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__packTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__setSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._makeVehicleVOAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.cancelButtonHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.onFiltersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, isMain, level, compatibleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.requestVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.submitButtonHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.updateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_resetSelectionS", 
    "as_selectTabS", 
    "as_setListDataS", 
    "as_setRangeSelectionS", 
    "as_setRosterLimitsS", 
    "as_setStaticDataS", 
    "as_setVehicleSelectionS", 
    "as_updateVehicleFiltersS", 
    "cancelButtonHandler", 
    "onFiltersUpdate", 
    "requestVehicleFilters", 
    "submitButtonHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_resetSelectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_selectTabS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setListDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setRangeSelectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setRosterLimitsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setStaticDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setVehicleSelectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_updateVehicleFiltersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.cancelButtonHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.onFiltersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, isMain, level, compatibleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.requestVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.submitButtonHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VEHICLE_SELECTOR_TAB_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleSelectorTab

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initFilter", 
    "_makeVehicleVOAction", 
    "_parseFilters", 
    "_updateData", 
    "_updateFilter", 
    "getFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._initFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._makeVehicleVOAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._parseFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._updateData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._updateFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase.getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.makeFiltersVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationIDRange, vTypeRange, vLevelRange)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.makeVehicleBasicVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.makeVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.RosterSlotSettingsWindowMeta.RosterSlotSettingsWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.setLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.requestVehicleFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.onFiltersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.cancelButtonHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__packTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__getSlotsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.updateSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__convertLevelsRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__addAditionalSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__packStaticData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__makeInitialSlotData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow.submitButtonHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindow._RosterSlotSettingsWindow__setSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CSRosterSlotSettingsWindow - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_updateVehicleFiltersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setVehicleSelectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_resetSelectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setRosterLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setListDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.requestVehicleFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.onFiltersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_selectTabS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.cancelButtonHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setRangeSelectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.submitButtonHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.RosterSlotSettingsWindowMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.CYBER_SPORT_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase.getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.RosterSlotSettingsWindow.VehicleSelectorBase._parseFilters (Runtime class dictionary)