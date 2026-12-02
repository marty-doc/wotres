# comp7_light.gui.game_control.comp7_light_progression_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7_light.gui.game_control.comp7_light_progression_controller
- **Objects:** 169
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.game_control.comp7_light_progression_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "BaseProgressionWithBattleQuests", 
    "COMP7_LIGHT_PROGRESSION_POINTS_SEEN", 
    "COMP7_LIGHT_UI_SECTION", 
    "Comp7LightProgressionController", 
    "Comp7LightQuests", 
    "Event", 
    "IComp7LightProgressionController", 
    "IEventsCache", 
    "ProgressionOnConfig", 
    "ProgressionOnTokensController", 
    "_QuestInListContainer", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getNonQuestBonuses", 
    "lzip", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PROGRESSION_FILTER_FUNC_KEY", 
    "_getQuestContainer", 
    "getBattleQuestData", 
    "getProgressionData", 
    "setSettings"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests._getQuestContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getBattleQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.COMP7_LIGHT_PROGRESSION_POINTS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LightProgressionPointsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.COMP7_LIGHT_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7Light

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getQuestContainer"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController._getQuestContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurrentStageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionLevelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.progressionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getPointsForLevel", 
    "_getStages", 
    "fini", 
    "getCurrentStageData", 
    "getProgressionLevelsData", 
    "isEnabled", 
    "isFinished", 
    "setSettings"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getCurrentStageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getProgressionLevelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ProgressionOnTokensController__onTokensUpdate", 
    "_cachePoints", 
    "_eventsCache", 
    "_getCachedPoints", 
    "_getPointsForLevel", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "progressionToken", 
    "saveCurPoints"
  ], 
  "bases": [
    "comp7_light.skeletons.gui.game_control.IComp7LightProgressionController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._cachePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getCachedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.progressionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_eventsCache", 
    "_filterFunc", 
    "getQuests", 
    "getQuestsOrder", 
    "setQuestsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer._filterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuestsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.setQuestsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.game_control.comp7_light_progression_controller.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.setQuestsIds (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer._filterFunc (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuestsOrder (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **INHERITS** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isFinished (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isEnabled (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getStages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getPointsForLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **INHERITS** -> comp7_light.skeletons.gui.game_control.IComp7LightProgressionController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.progressionToken (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getCachedPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getPointsForLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._cachePoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests - **INHERITS** -> comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests._getQuestContainer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getBattleQuestData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_progression_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7_light.gui.game_control.comp7_light_progression_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController - **INHERITS** -> comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController._getQuestContainer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightQuests - **INHERITS** -> comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer (Runtime class __bases__)