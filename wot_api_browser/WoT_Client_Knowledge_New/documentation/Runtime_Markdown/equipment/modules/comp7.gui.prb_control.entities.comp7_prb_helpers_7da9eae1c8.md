# comp7.gui.prb_control.entities.comp7_prb_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.comp7_prb_helpers
- **Objects:** 166
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.prb_control.entities.comp7_prb_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/comp7_prb_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_HANGAR_ALIAS", 
    "Comp7PrbAction", 
    "Comp7ViewPresenter", 
    "GUI_START_BEHAVIOR", 
    "IComp7Controller", 
    "ISettingsCore", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "comp7_events", 
    "createComp7Squad", 
    "dependency", 
    "isComp7OnboardingShouldBeShown", 
    "isComp7WhatsNewShouldBeShown", 
    "logging", 
    "selectComp7", 
    "sf_lobby"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.COMP7_HANGAR_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7Hangar

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSquadSize"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbAction"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction.getSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7ViewPresenter__app", 
    "_Comp7ViewPresenter__comp7Ctrl", 
    "_Comp7ViewPresenter__isHangarViewLoaded", 
    "_Comp7ViewPresenter__isViewShown", 
    "_Comp7ViewPresenter__onViewLoaded", 
    "_Comp7ViewPresenter__settingsCore", 
    "_Comp7ViewPresenter__showOnboarding", 
    "_Comp7ViewPresenter__showView", 
    "_Comp7ViewPresenter__showWhatsNew", 
    "_Comp7ViewPresenter__subscribe", 
    "_Comp7ViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7", 
    "COMP7_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.prb_control.entities.comp7_prb_helpers.createComp7Squad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.isComp7OnboardingShouldBeShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.isComp7WhatsNewShouldBeShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.selectComp7

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.comp7_prb_helpers.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.prb_control.entities.comp7_prb_helpers.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showView (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7ViewPresenter._Comp7ViewPresenter__app (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.isReady (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.clear (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.storages (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.options (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers - **IMPORTS** -> adisp (Runtime module namespace reference)
- comp7.gui.prb_control.entities.comp7_prb_helpers.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.prb_control.entities.comp7_prb_helpers.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.comp7_prb_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.Comp7PrbAction.getSquadSize (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.comp7_prb_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.comp7_prb_helpers - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)