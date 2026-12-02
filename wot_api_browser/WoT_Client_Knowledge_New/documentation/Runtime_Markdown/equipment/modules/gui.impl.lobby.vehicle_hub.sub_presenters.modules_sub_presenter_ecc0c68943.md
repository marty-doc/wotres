# gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:14:07

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AccountSettings", 
    "BECOME_ELITE_VEHICLES_WATCHED", 
    "GUINode", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ItemsActionsFactory", 
    "ModulesModel", 
    "ModulesSubPresenter", 
    "ModulesTreeViewDumper", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "R", 
    "ResearchItemDisplayModel", 
    "ResearchItemModel", 
    "ResearchItemsData", 
    "SubPresenterBase", 
    "TOOLTIPS_CONSTANTS", 
    "TTListenerDecorator", 
    "VehPostProgressionEntryPointTooltip", 
    "VehicleMechanicModel", 
    "absolute_import", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "dumpers", 
    "events", 
    "fillIntsArray", 
    "g_currentPreviewVehicle", 
    "needToShowCounter", 
    "showVehPostProgressionView", 
    "showVehicleHubModules", 
    "typing", 
    "updateViewedItems"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.BECOME_ELITE_VEHICLES_WATCHED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

becomeEliteWatched

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GUINode(id, state, unlockProps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GUINode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GUINode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "fieldModificationModel", 
    "getCurrentResearchItems", 
    "getCurrentResearchItemsType", 
    "getFieldModificationModelType", 
    "getPrevResearchItems", 
    "getPrevResearchItemsType", 
    "getResearchItems", 
    "getResearchItemsType", 
    "onBuyAndInstallItem", 
    "onInstallItem", 
    "onSellItem", 
    "onUnlockItem", 
    "onVehicleChange", 
    "setCurrentResearchItems", 
    "setPrevResearchItems", 
    "setResearchItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getFieldModificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setResearchItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "_ModulesSubPresenter__buyAndInstallItem", 
    "_ModulesSubPresenter__changeVehicle", 
    "_ModulesSubPresenter__fillResearchItemDisplayModel", 
    "_ModulesSubPresenter__fillResearchItemModel", 
    "_ModulesSubPresenter__fillResearchModels", 
    "_ModulesSubPresenter__getNodesToUpdate", 
    "_ModulesSubPresenter__installItem", 
    "_ModulesSubPresenter__onBuyVehicleWindowClosed", 
    "_ModulesSubPresenter__onEliteWindowClosed", 
    "_ModulesSubPresenter__onPostProgression", 
    "_ModulesSubPresenter__onVehicleBecomeElite", 
    "_ModulesSubPresenter__onVehicleBecomeUnlock", 
    "_ModulesSubPresenter__sellItem", 
    "_ModulesSubPresenter__unlockItem", 
    "_ModulesSubPresenter__updateFieldModification", 
    "_ModulesSubPresenter__updateResearchItemsMap", 
    "_ModulesSubPresenter__updateVehTypeXP", 
    "_c11nService", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onSyncCompleted", 
    "_subscribe", 
    "_unsubscribe", 
    "clearSelectedNation", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "invalidateBlueprintMode", 
    "invalidateBlueprints", 
    "invalidateCredits", 
    "invalidateDiscounts", 
    "invalidateElites", 
    "invalidateFreeXP", 
    "invalidateGold", 
    "invalidateInventory", 
    "invalidatePrbState", 
    "invalidateRent", 
    "invalidateRestore", 
    "invalidateUnlocks", 
    "invalidateVTypeXP", 
    "invalidateVehCompare", 
    "invalidateVehLocks", 
    "invalidateVehPostProgression", 
    "invalidateVehicleCollectorState", 
    "invalidateWalletStatus", 
    "isUnlockShowed", 
    "redraw", 
    "setVehicleHubCtx", 
    "updateResearchItems", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__buyAndInstallItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__changeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemDisplayModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, researchItemsModel, researchItemsMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__getNodesToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invalidationResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__installItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onBuyVehicleWindowClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onEliteWindowClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__unlockItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateFieldModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateResearchItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invalidationResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateVehTypeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.clearSelectedNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprintMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateElites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateFreeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidatePrbState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVTypeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehicleCollectorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.isUnlockShowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.redraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.setVehicleHubCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.updateResearchItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemData", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "canTradeIn", 
    "canTradeOff", 
    "change2Unlocked", 
    "changeLast2Buy", 
    "hasBlueprints", 
    "inInventory", 
    "isActionVehicle", 
    "isAnnouncement", 
    "isAvailable2Buy", 
    "isAvailable2Sell", 
    "isAvailable2Unlock", 
    "isBuyForCredits", 
    "isBuyForGold", 
    "isCollectible", 
    "isCollectibleActionVehicle", 
    "isInstalled", 
    "isNext2Unlock", 
    "isPremium", 
    "isRentAvailable", 
    "isRentalOver", 
    "isRestoreAvailable", 
    "isUnlocked", 
    "isVehicleCanBeChanged", 
    "isWasInBattle", 
    "printStates", 
    "remove", 
    "removeIfHas", 
    "setNext2Unlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.changeLast2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, isLast2Buy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.hasBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.inInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectibleActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentalOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isVehicleCanBeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isWasInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.printStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.setNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE"
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getLevel", 
    "getPath", 
    "getPathType", 
    "getRenderer", 
    "setId", 
    "setLevel", 
    "setPath", 
    "setRenderer"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPathType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getRenderer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setRenderer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "_initialize", 
    "getAutoUnlocked", 
    "getEarnedXp", 
    "getHasEnoughCurrency", 
    "getHasEnoughXP", 
    "getId", 
    "getImage", 
    "getIsDisabled", 
    "getIsDiscountedPrice", 
    "getIsDiscountedXp", 
    "getIsElite", 
    "getIsInInventory", 
    "getIsInstalled", 
    "getIsResearched", 
    "getLevel", 
    "getMechanics", 
    "getMechanicsType", 
    "getPath", 
    "getPathType", 
    "getPriceAmount", 
    "getPriceCurrency", 
    "getPrimaryClass", 
    "getRenderer", 
    "getRequiredXp", 
    "getState", 
    "getUrgentIds", 
    "getUrgentIdsType", 
    "getUserName", 
    "setAutoUnlocked", 
    "setEarnedXp", 
    "setHasEnoughCurrency", 
    "setHasEnoughXP", 
    "setId", 
    "setImage", 
    "setIsDisabled", 
    "setIsDiscountedPrice", 
    "setIsDiscountedXp", 
    "setIsElite", 
    "setIsInInventory", 
    "setIsInstalled", 
    "setIsResearched", 
    "setLevel", 
    "setMechanics", 
    "setPath", 
    "setPriceAmount", 
    "setPriceCurrency", 
    "setPrimaryClass", 
    "setRenderer", 
    "setRequiredXp", 
    "setState", 
    "setUrgentIds", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getAutoUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getEarnedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsResearched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanicsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPathType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPrimaryClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRenderer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRequiredXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setAutoUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setEarnedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsResearched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPrimaryClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRenderer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRequiredXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUrgentIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path, maxPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._addTopNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._findNext2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodes_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getAnnouncementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, path, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNewCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, level, oldCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodeData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodesToInvalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getRootUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAutoUnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootItem, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._setModuleInstaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clearRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevelByItemCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getUrgentIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateVehicleCollectorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isInstallItemsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isRedrawNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.setRootCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SubPresenterBase__vhCtx", 
    "_itemsCache", 
    "currentVehicle", 
    "initialize", 
    "setVehicleHubCtx", 
    "vehicleHubCtx"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.currentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.setVehicleHubCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.vehicleHubCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TOOLTIPS_CONSTANTS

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_blueprints", 
    "_items", 
    "_prbListener", 
    "_rent", 
    "_restore", 
    "_stats", 
    "_wallet", 
    "startListen", 
    "stopListen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.startListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, page)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator"
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.stopListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator"
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehPostProgressionEntryPointTooltip__getStatus", 
    "_VehPostProgressionEntryPointTooltip__itemsCache", 
    "_VehPostProgressionEntryPointTooltip__parentScreen", 
    "_VehPostProgressionEntryPointTooltip__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.needToShowCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.showVehPostProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.showVehicleHubModules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.updateViewedItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **INHERITS** -> gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.clearSelectedNation (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateDiscounts (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onPostProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidatePrbState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateWalletStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__changeVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.isUnlockShowed (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__unlockItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateCredits (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateVehTypeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._subscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVTypeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.updateResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__sellItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.redraw (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__getNodesToUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehCompare (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.vehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onBuyVehicleWindowClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateResearchItemsMap (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__buyAndInstallItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateGold (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__updateFieldModification (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onVehicleBecomeElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__onEliteWindowClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateBlueprintMode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateVehLocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__fillResearchItemDisplayModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter._ModulesSubPresenter__installItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateRestore (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateElites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesSubPresenter.invalidateFreeXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.vehicleHubCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.SubPresenterBase.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemDisplayModel.getPathType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.techtree.dumpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.startListen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.TTListenerDecorator.stopListen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesTreeViewDumper._getItemData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setEarnedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUrgentIdsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPriceAmount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getRequiredXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setAutoUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getAutoUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsResearched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsResearched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPriceAmount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsInInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRequiredXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPrimaryClass (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughXP (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsInInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsDiscountedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getImage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setImage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setHasEnoughCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getHasEnoughCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsDiscountedPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setRenderer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getPathType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.getEarnedXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemModel.setPrimaryClass (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.inInventory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.printStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.add (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.remove (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.load (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._canSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getFieldModificationModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setCurrentResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getCurrentResearchItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.fieldModificationModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.setPrevResearchItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getPrevResearchItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.modules_sub_presenter.ModulesModel.getResearchItemsType (Runtime class dictionary)