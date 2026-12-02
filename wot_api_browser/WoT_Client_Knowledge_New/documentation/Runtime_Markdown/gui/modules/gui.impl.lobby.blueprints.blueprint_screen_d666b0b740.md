# gui.impl.lobby.blueprints.blueprint_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.blueprints.blueprint_screen
- **Objects:** 246
- **Updated:** 2026-12-02 11:10:58

## Objects

### gui.impl.lobby.blueprints.blueprint_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/blueprints/blueprint_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "BlueprintScreen", 
    "BlueprintScreenModel", 
    "BlueprintScreenSchemeItemModel", 
    "BlueprintScreenTooltips", 
    "BlueprintTypes", 
    "BlueprintValuePrice", 
    "DISCOUNT_TYPE", 
    "FragmentsBalanceContent", 
    "IConnectionManager", 
    "IItemsCache", 
    "R", 
    "SPECIAL_BLUEPRINT_LEVEL", 
    "STORAGE_BLUEPRINTS_CAROUSEL_FILTER", 
    "TOOLTIPS_CONSTANTS", 
    "UnlockItemActionWithResult", 
    "VEHICLES_WITH_BLUEPRINT_CONFIRM", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "adisp_process", 
    "createTooltipData", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "factory", 
    "g_blueprintGenerator", 
    "g_clientUpdateManager", 
    "g_techTreeDP", 
    "getBlueprintTooltipData", 
    "getLobbyStateMachine", 
    "getNationalFragmentCD", 
    "getVehTypeIconName", 
    "int2roman", 
    "nations", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_BlueprintScreen__accountSettings", 
    "_BlueprintScreen__addListeners", 
    "_BlueprintScreen__checkIsVehicleAvailable", 
    "_BlueprintScreen__connectionMgr", 
    "_BlueprintScreen__convertedIndexes", 
    "_BlueprintScreen__discount", 
    "_BlueprintScreen__fullXpCost", 
    "_BlueprintScreen__getConvertedIndexes", 
    "_BlueprintScreen__getLayout", 
    "_BlueprintScreen__getTooltipData", 
    "_BlueprintScreen__isConversionAvailable", 
    "_BlueprintScreen__itemsCache", 
    "_BlueprintScreen__onBlueprintsSettingsChanged", 
    "_BlueprintScreen__onCloseAction", 
    "_BlueprintScreen__onGoToAllConversion", 
    "_BlueprintScreen__onGoToConversionScreen", 
    "_BlueprintScreen__onOpenVehicleViewBtnClicked", 
    "_BlueprintScreen__onResearchVehicle", 
    "_BlueprintScreen__onSubmitUnavailableConfirm", 
    "_BlueprintScreen__onUnlockVehicle", 
    "_BlueprintScreen__onUpdateBlueprints", 
    "_BlueprintScreen__onUpdateXP", 
    "_BlueprintScreen__removeListeners", 
    "_BlueprintScreen__updateConversionData", 
    "_BlueprintScreen__updateLayout", 
    "_BlueprintScreen__updateResearchPrice", 
    "_BlueprintScreen__vehicle", 
    "_BlueprintScreen__xpCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__checkIsVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getConvertedIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ttId, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__isConversionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onBlueprintsSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onCloseAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToAllConversion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToConversionScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onOpenVehicleViewBtnClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onResearchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onSubmitUnavailableConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUnlockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateConversionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateResearchPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "INIT", 
    "UPDATE", 
    "_initialize", 
    "conversionMaxCost", 
    "getBackBtnLabel", 
    "getBlueprintAnimPaused", 
    "getConversionAvailable", 
    "getConversionMaxCostType", 
    "getCost", 
    "getCurrentStateView", 
    "getDiscount", 
    "getDiscountAbs", 
    "getFilledCount", 
    "getIsAvailableForUnlock", 
    "getIsElite", 
    "getIsPurchased", 
    "getIsSchemeFullCompleted", 
    "getIsUnlocked", 
    "getMaxConvertibleFragmentCount", 
    "getNeedXpToUnlock", 
    "getReceivedCount", 
    "getSchemeCols", 
    "getSchemeItems", 
    "getSchemeRows", 
    "getShowBlueprintInfotypeIcon", 
    "getShowUnavailableConfirm", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleType", 
    "onClose", 
    "onGoToAllConversion", 
    "onGoToConversionScreen", 
    "onOpenVehicleViewBtnClicked", 
    "onResearchVehicle", 
    "onSubmitUnavailableConfirm", 
    "setBackBtnLabel", 
    "setBlueprintAnimPaused", 
    "setConversionAvailable", 
    "setCost", 
    "setCurrentStateView", 
    "setDiscount", 
    "setDiscountAbs", 
    "setFilledCount", 
    "setIsAvailableForUnlock", 
    "setIsElite", 
    "setIsPurchased", 
    "setIsSchemeFullCompleted", 
    "setIsUnlocked", 
    "setMaxConvertibleFragmentCount", 
    "setNeedXpToUnlock", 
    "setReceivedCount", 
    "setSchemeCols", 
    "setSchemeItems", 
    "setSchemeRows", 
    "setShowBlueprintInfotypeIcon", 
    "setShowUnavailableConfirm", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.conversionMaxCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBlueprintAnimPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionMaxCostType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCurrentStateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscountAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getFilledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsAvailableForUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsSchemeFullCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getMaxConvertibleFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getNeedXpToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getReceivedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeCols

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeRows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowBlueprintInfotypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowUnavailableConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBlueprintAnimPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setConversionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCurrentStateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscountAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setFilledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsAvailableForUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsSchemeFullCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setMaxConvertibleFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setNeedXpToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setReceivedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeCols

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeRows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowBlueprintInfotypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowUnavailableConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsNew", 
    "getReceived", 
    "setIsNew", 
    "setReceived"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TOOLTIP_BLUEPRINT", 
    "TOOLTIP_BLUEPRINT_CONVERT_COUNT", 
    "TOOLTIP_BLUEPRINT_ITEM_PLACE", 
    "TOOLTIP_XP_DISCOUNT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getHasDelimeter", 
    "getIcon", 
    "getItemCD", 
    "getNotEnough", 
    "getTooltipId", 
    "getType", 
    "getValue", 
    "setHasDelimeter", 
    "setIcon", 
    "setItemCD", 
    "setNotEnough", 
    "setTooltipId", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getHasDelimeter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getNotEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setHasDelimeter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setNotEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.DISCOUNT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_FragmentsBalanceContent__getFragmentCount", 
    "_FragmentsBalanceContent__getTooltipData", 
    "_FragmentsBalanceContent__itemsCache", 
    "_FragmentsBalanceContent__onUpdateBlueprints", 
    "_FragmentsBalanceContent__updateModel", 
    "_FragmentsBalanceContent__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ttId, fragmentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.blueprints.blueprint_screen.STORAGE_BLUEPRINTS_CAROUSEL_FILTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STORAGE_BLUEPRINTS_CAROUSEL_FILTER

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.blueprints.blueprint_screen.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_UnlockItemActionWithResult__unlockAsyncItem", 
    "doAsyncAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult.doAsyncAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.VEHICLES_WITH_BLUEPRINT_CONFIRM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showedBlueprintConfirm

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.blueprints.blueprint_screen.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewFlags"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.blueprints.blueprint_screen.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.g_blueprintGenerator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BlueprintGenerator__pendingCompound", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_BlueprintGenerator__cachedCompound", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__layouts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__inProgress", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.getBlueprintTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ttId, itemCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.getNationalFragmentCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.getVehTypeIconName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.blueprints.blueprint_screen.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.blueprints.blueprint_screen.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setReceived (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getReceived (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeCols (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBackBtnLabel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBlueprintAnimPaused (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsSchemeFullCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsAvailableForUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionMaxCostType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.conversionMaxCost (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeItems (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeItems (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setFilledCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeCols (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBackBtnLabel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscountAbs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getNeedXpToUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setReceivedCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCurrentStateView (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowBlueprintInfotypeIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeRows (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCurrentStateView (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setNeedXpToUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setMaxConvertibleFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsPurchased (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getReceivedCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowBlueprintInfotypeIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscountAbs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsPurchased (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCost (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsAvailableForUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeRows (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCost (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsSchemeFullCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBlueprintAnimPaused (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getMaxConvertibleFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getFilledCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setNotEnough (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setHasDelimeter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getHasDelimeter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getItemCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getNotEnough (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setItemCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen - **EXPOSES_RUNTIME_INSTANCE** -> helpers.blueprint_generator.BlueprintGenerator (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult - **INHERITS** -> gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult.doAsyncAction (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.DISCOUNT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getLayout (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateLayout (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateXP (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onOpenVehicleViewBtnClicked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__isConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__checkIsVehicleAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onBlueprintsSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onSubmitUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateResearchPrice (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onResearchVehicle (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateBlueprints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateConversionData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToConversionScreen (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUnlockVehicle (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onCloseAction (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__addListeners (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__removeListeners (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToAllConversion (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getConvertedIndexes (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_PROPERTY** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__updateModel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent - **DECLARES_METHOD** -> gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._initialize (Runtime class dictionary)