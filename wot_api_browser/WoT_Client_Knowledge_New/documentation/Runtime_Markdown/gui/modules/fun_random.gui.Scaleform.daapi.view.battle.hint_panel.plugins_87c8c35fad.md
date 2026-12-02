# fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins
- **Objects:** 117
- **Updated:** 2026-12-02 10:59:19

## Objects

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/battle/hint_panel/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "FUN_RANDOM_HINT_SECTION", 
    "FunRandomHelpPlugin", 
    "FunRandomPreBattleHintPlugin", 
    "FunSubModesWatcher", 
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HelpPlugin", 
    "HintPriority", 
    "PreBattleHintPlugin", 
    "absolute_import", 
    "hasBattleSubMode", 
    "updatePlugins"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings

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

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FUN_RANDOM_HINT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomHintSection

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HINTS_LEFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hintsLeft

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpHintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_HINT_TIMEOUT", 
    "_HelpPlugin__callbackDelayer", 
    "_HelpPlugin__handleLoadView", 
    "_HelpPlugin__hide", 
    "_HelpPlugin__hintContext", 
    "_HelpPlugin__hintPriority", 
    "_HelpPlugin__isActive", 
    "_HelpPlugin__isInDisplayPeriod", 
    "_HelpPlugin__isShown", 
    "_HelpPlugin__isVisible", 
    "_HelpPlugin__onBattleLoading", 
    "_HelpPlugin__onHintShown", 
    "_HelpPlugin__settingKey", 
    "_HelpPlugin__settingSectionName", 
    "_HelpPlugin__settings", 
    "_HelpPlugin__showHint", 
    "_getHint", 
    "_localeRes", 
    "_sessionProvider", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, vehicle, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin"
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.hasBattleSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.updatePlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (plugins)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpHintContext - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomPreBattleHintPlugin.isSuitable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__hide (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.stop (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.setPeriod (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._getHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HelpPlugin.start (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.HintPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins.FunRandomHelpPlugin.isSuitable (Runtime class dictionary)