# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper
- **Objects:** 83
- **Updated:** 2026-12-02 10:58:42

## Objects

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/comp7_light_gui_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_LIGHT_LAST_SEASON", 
    "COMP7_LIGHT_UI_SECTION", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency", 
    "isComp7LightIntroShouldBeShown", 
    "updateComp7LightLastSeason"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.COMP7_LIGHT_LAST_SEASON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LightLastSeason

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.COMP7_LIGHT_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7Light

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.isComp7LightIntroShouldBeShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.updateComp7LightLastSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipment (Runtime class dictionary)