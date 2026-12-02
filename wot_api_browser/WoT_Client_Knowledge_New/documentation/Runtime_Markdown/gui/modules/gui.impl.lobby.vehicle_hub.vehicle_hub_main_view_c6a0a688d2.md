# gui.impl.lobby.vehicle_hub.vehicle_hub_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.vehicle_hub_main_view
- **Objects:** 297
- **Updated:** 2026-12-02 11:14:09

## Objects

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "CameraRelatedEvents", 
    "CollectorVehicleConsts", 
    "ComparisonModel", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRentalsController", 
    "IRoutableView", 
    "IVehicleComparisonBasket", 
    "MenuItemModel", 
    "OrderedDict", 
    "PresentersMap", 
    "R", 
    "RS_PDATA_KEY", 
    "ResearchPurchaseSubPresenter", 
    "StateIdsObserver", 
    "SubModelInfo", 
    "SubstateRouter", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_TAGS", 
    "VIEWED_MODULES_SECTION", 
    "VehicleBuyEvent", 
    "VehicleHubCharacteristicsPresenter", 
    "VehicleHubCtx", 
    "VehicleHubMainView", 
    "VehicleHubViewModel", 
    "VehicleHubWalletPresenter", 
    "VehicleHubWindow", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_REQUIRED_TAGS", 
    "_VehicleHubStatesObserver", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "createTooltipData", 
    "dependency", 
    "events", 
    "fillVehicleInfo", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_tankActiveCamouflage", 
    "getLobbyStateMachine", 
    "getVehicleResearchInfo", 
    "itervalues", 
    "namedtuple", 
    "partial", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.BackportTooltipWindow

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CollectorVehicleConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CAN_NOT_COMPARE", 
    "DISABLED_FULL_BASKET", 
    "DISABLED_ON_SERVER", 
    "ENABLED", 
    "_initialize", 
    "getStatus", 
    "onAddToComparison", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getTabName", 
    "setCounter", 
    "setTabName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getTabName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setTabName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PresentersMap__loadArmor", 
    "_PresentersMap__loadModules", 
    "_PresentersMap__loadOverview", 
    "_PresentersMap__loadStats", 
    "_PresentersMap__loadVehSkillTree", 
    "_PresentersMap__makeSubModel", 
    "_PresentersMap__tryToLoadPresenter", 
    "clear", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadArmor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadVehSkillTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__makeSubModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__tryToLoadPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.RS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

renewableSub

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ResearchPurchaseSubPresenter__fillResearchPurchase", 
    "_ResearchPurchaseSubPresenter__fillViewModel", 
    "_ResearchPurchaseSubPresenter__isHeroTank", 
    "_ResearchPurchaseSubPresenter__onAction", 
    "_ResearchPurchaseSubPresenter__onLBStatusChanged", 
    "_ResearchPurchaseSubPresenter__onRestoreChanged", 
    "_ResearchPurchaseSubPresenter__onShowBlueprint", 
    "_ResearchPurchaseSubPresenter__onSyncCompleted", 
    "_ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected", 
    "_ResearchPurchaseSubPresenter__onWalletStatusChanged", 
    "_ResearchPurchaseSubPresenter__promo", 
    "_ResearchPurchaseSubPresenter__purchaseHeroTank", 
    "_ResearchPurchaseSubPresenter__setActionState", 
    "_eventsCache", 
    "_getEvents", 
    "_getListeners", 
    "_heroTanks", 
    "_lootBoxesCtrl", 
    "_restores", 
    "_tradeIn", 
    "_wallet", 
    "initialize", 
    "setVehicleHubCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionState, actionStateReason, veh, vehPrice, currency, money, shop, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.setVehicleHubCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SubModelInfo(ID, presenter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SubModelInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SubModelInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VIEWED_MODULES_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mua

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleBuyEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_getIsOpened", 
    "_getParamTooltips", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getIsOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getParamTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleHubCtx(intCD, vehicleStrCD, style, outfit)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "intCD", 
    "outfit", 
    "style", 
    "vehicleStrCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleHubCtx object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleHubCtx object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.style

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.vehicleStrCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_VehicleHubMainView__clearAllSubPresenters", 
    "_VehicleHubMainView__comparisonBasket", 
    "_VehicleHubMainView__disabledTabs", 
    "_VehicleHubMainView__getMenuItems", 
    "_VehicleHubMainView__getUnviewedResearchedModulesCount", 
    "_VehicleHubMainView__getVehSkillTreeVisibility", 
    "_VehicleHubMainView__itemsCache", 
    "_VehicleHubMainView__onAccountSettingsChanging", 
    "_VehicleHubMainView__onAddToComparison", 
    "_VehicleHubMainView__onClientUpdate", 
    "_VehicleHubMainView__onInventoryUpdate", 
    "_VehicleHubMainView__onMouseOver3dScene", 
    "_VehicleHubMainView__onMoveSpace", 
    "_VehicleHubMainView__onNavigationChanged", 
    "_VehicleHubMainView__onRentChange", 
    "_VehicleHubMainView__onResize", 
    "_VehicleHubMainView__onTradeOffSelectedChanged", 
    "_VehicleHubMainView__onVehCompareBasketChanged", 
    "_VehicleHubMainView__onVehicleBecomeElite", 
    "_VehicleHubMainView__onVehicleHubCtxChanged", 
    "_VehicleHubMainView__onVehsLockUpdate", 
    "_VehicleHubMainView__registerSubModels", 
    "_VehicleHubMainView__rentals", 
    "_VehicleHubMainView__setCommonInfo", 
    "_VehicleHubMainView__switchSubView", 
    "_VehicleHubMainView__updateComparisonInfo", 
    "_VehicleHubMainView__updateMenuItems", 
    "_VehicleHubMainView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "getRouterModel", 
    "stateExited", 
    "vehicleCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__clearAllSubPresenters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getUnviewedResearchedModulesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getVehSkillTreeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAddToComparison

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onClientUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onNavigationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onRentChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onResize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onTradeOffSelectedChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleBecomeElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleHubCtxChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehsLockUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__registerSubModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__setCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__switchSubView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateComparisonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.stateExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.vehicleCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR", 
    "MODULES", 
    "OVERVIEW", 
    "STATS", 
    "VEH_SKILL_TREE", 
    "_initialize", 
    "armorModel", 
    "comparisonModel", 
    "getArmorModelType", 
    "getComparisonModelType", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModulesModelType", 
    "getOverviewModelType", 
    "getResearchPurchaseModelType", 
    "getRouterType", 
    "getStatsModelType", 
    "getVehSkillTreeModelType", 
    "getVehicleInfoModelType", 
    "modulesModel", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onResize", 
    "overviewModel", 
    "researchPurchaseModel", 
    "router", 
    "setMenuItems", 
    "statsModel", 
    "vehSkillTreeModel", 
    "vehicleInfoModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.armorModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Armor and Protection, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.comparisonModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getArmorModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Armor and Protection, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getComparisonModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getModulesModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getOverviewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getResearchPurchaseModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getStatsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehSkillTreeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehicleInfoModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.modulesModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.overviewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.researchPurchaseModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.statsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehSkillTreeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehicleInfoModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWalletPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.WalletPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWindow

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

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl"
}

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleHubStatesObserver__itemsCache", 
    "_VehicleHubStatesObserver__setupPreviewTank", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver._VehicleHubStatesObserver__setupPreviewTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_currentPreviewVehicle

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Equipment and Consumables

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.getVehicleResearchInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadVehSkillTree (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadArmor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.PresentersMap._PresentersMap__loadOverview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getParamTooltips (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getIsOpened (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCharacteristicsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ComparisonModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleBuyEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getUnviewedResearchedModulesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehCompareBasketChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onClientUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.stateExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onRentChange (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onResize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAddToComparison (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getVehSkillTreeVisibility (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleBecomeElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehicleHubCtxChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__setCommonInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onVehsLockUpdate (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__clearAllSubPresenters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView.vehicleCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onNavigationChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__switchSubView (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__onTradeOffSelectedChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__registerSubModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__updateComparisonInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__vehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__disabledTabs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubMainView._VehicleHubMainView__getMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **INHERITS** -> gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWalletPresenter - **INHERITS** -> gui.impl.lobby.page.wallet_presenter.WalletPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getComparisonModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.researchPurchaseModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getStatsModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.overviewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getArmorModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehSkillTreeModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getModulesModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.modulesModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.vehicleInfoModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.armorModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.statsModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.comparisonModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getResearchPurchaseModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehicleInfoModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getOverviewModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.router (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubViewModel.getVehSkillTreeModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.setTabName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.MenuItemModel.getTabName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.outfit (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.style (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.intCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.VehicleHubCtx.vehicleStrCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view._VehicleHubStatesObserver._VehicleHubStatesObserver__setupPreviewTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view.Event.clear (Runtime class dictionary)