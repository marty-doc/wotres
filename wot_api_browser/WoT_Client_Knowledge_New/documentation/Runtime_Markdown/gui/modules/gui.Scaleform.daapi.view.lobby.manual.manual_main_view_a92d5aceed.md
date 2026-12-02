# gui.Scaleform.daapi.view.lobby.manual.manual_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.manual.manual_main_view
- **Objects:** 179
- **Updated:** 2026-12-02 11:01:33

## Objects

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/manual/manual_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "ManualMainView", 
    "ManualMainViewMeta", 
    "ManualViewBase", 
    "RES_ICONS", 
    "_logger", 
    "absolute_import", 
    "events", 
    "logging", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ManualMainView__onChapterClosed", 
    "_dispose", 
    "_populate", 
    "addCounter", 
    "closeView", 
    "onChapterOpenedS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
    "gui.Scaleform.daapi.view.meta.ManualMainViewMeta.ManualMainViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._ManualMainView__onChapterClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.addCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.onChapterOpenedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_setChaptersS", 
    "as_setDescrLabelBackBtnS", 
    "as_setPageBackgroundS", 
    "as_showBackBtnS", 
    "as_showCloseBtnS", 
    "closeView", 
    "onBackButton", 
    "onChapterOpenedS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setChaptersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setDescrLabelBackBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setPageBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showBackBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showCloseBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onBackButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onChapterOpenedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BC_HANGAR_MUSIC_GUIDE_ENTER_SOUND_ID", 
    "BC_HANGAR_MUSIC_GUIDE_EXIT_SOUND_ID", 
    "SOUND_SPACE", 
    "SOUND_STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MENU_GUIDE", 
    "_COMMON_SOUND_SPACE", 
    "_ManualViewBase__onServerSettingChanged", 
    "_close", 
    "closeView", 
    "lobbyContext", 
    "manualController"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._ManualViewBase__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_main_view._logger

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

- gui.Scaleform.daapi.view.lobby.manual.manual_main_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showCloseBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_showBackBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onChapterOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setPageBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setChaptersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.as_setDescrLabelBackBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainViewMeta.onBackButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._ManualViewBase__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualViewBase._close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ManualMainViewMeta.ManualMainViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._ManualMainView__onChapterClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.onChapterOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView.addCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_main_view.ManualMainView._dispose (Runtime class dictionary)