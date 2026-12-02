# fun_random.gui.impl.lobby.hangar.fun_random_hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.fun_random_hangar
- **Objects:** 350
- **Updated:** 2026-12-02 10:59:41

## Objects

### fun_random.gui.impl.lobby.hangar.fun_random_hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/fun_random_hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "AccountSettings", 
    "AccountStyles", 
    "ClientSelectableCameraObject", 
    "CrewPresenter", 
    "DynamicEconomicsPresenter", 
    "EVENT_BUS_SCOPE", 
    "FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER", 
    "FunRandomCarouselFilter", 
    "FunRandomHangar", 
    "FunRandomHangarWindow", 
    "FunRandomLoadoutPresenter", 
    "FunRandomModeStatePresenter", 
    "FunRandomModifiersPresenter", 
    "FunRandomUserMissionsPresenter", 
    "FunRandomVehicleFiltersDataProvider", 
    "FunRandomVehicleInventoryPresenter", 
    "FunRandomVehiclesFilterComponent", 
    "FunRandomVehiclesInfoPresenter", 
    "FunSubModeAccountSettings", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "MainMenuPresenter", 
    "Milestones", 
    "PetObjectTooltipPresenter", 
    "R", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "REQ_CRITERIA", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "UNKNOWN_EVENT_ID", 
    "VehicleMenuPresenter", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "hasDesiredSubMode", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__updateCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.recalculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.vehiclesWith3DStyles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addPerkModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, state, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, skills, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, bonusType, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getPerkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skill, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setCommanderBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateCrewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCrewPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomBannerLastVisitedSeasonBorder

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onReady", 
    "_statsCollector"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FunRandomLoadoutPresenter__onSubModeChanged", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._FunRandomLoadoutPresenter__onSubModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FunRandomModeStatePresenter__invalidateAll", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._FunRandomModeStatePresenter__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Security and Validation

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateData", 
    "createToolTipContent", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBaseSpecialSection"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter._autoSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomVehiclesFilterComponent__createCriteria", 
    "_FunRandomVehiclesFilterComponent__getSubModeCriteria", 
    "_FunRandomVehiclesFilterComponent__onSubModeChanged", 
    "destroy", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_KEY_BINDINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarKeyBindings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.allVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.getAllVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HangarVehicleParamsPresenter__loadoutController", 
    "_HangarVehicleParamsPresenter__onInteractorUpdated", 
    "_HangarVehicleParamsPresenter__onItemUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getComparator", 
    "_getDefaultVehicle", 
    "_getEvents", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.getVehicleMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.vehicleMenu

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hoveredObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RANDOM_HANGAR_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestedTeaserID, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, showCallback, closeCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, promoCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent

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

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowFlags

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.g_currentPreviewVehicle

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Timers and Scheduling

### fun_random.gui.impl.lobby.hangar.fun_random_hangar.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.onEnterState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.isObservingState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SubstateRouter.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.reset (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.stop (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.update (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.start (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter - **INHERITS** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.IRoutableView.getRouterModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomCarouselFilter - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomLoadoutPresenter._FunRandomLoadoutPresenter__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.setEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._initChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.getChildByPosId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._setChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._registerChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._constructChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._prepareChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._removeChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._unregisterChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.dependents (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._getChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangarWindow._onReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomVehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.KeyBindingsModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModeStatePresenter._FunRandomModeStatePresenter__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.allVehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.Milestones._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NONE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.SHELL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.SECRET (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BADGE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ALL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getParams (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setRoute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.getRoute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RouterModel.setParams (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._createTankmanModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter.finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **INHERITS** -> battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomModifiersPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.criteria (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.AccountStyles.recalculate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.enable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.disable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.RandomHangarBlur.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.blur (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__escapeHandler (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__processAccountSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__app (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar.getRouterModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__initializeSubSystems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._onShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.FunRandomHangar._FunRandomHangar__createSelectableLogic (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onClosed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onMinimize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.center (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.area (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.move (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.cascade (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl.windowModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.WindowImpl._onDecoratorReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._navigateTo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.fun_random_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.fun_random_hangar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)