# last_stand.gui.game_control.ls_vehicle_selection_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_vehicle_selection_controller
- **Objects:** 120
- **Updated:** 2026-12-02 11:20:36

## Objects

### last_stand.gui.game_control.ls_vehicle_selection_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_vehicle_selection_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "LAST_STAND_ARENA_BONUS_TYPES", 
    "LSVehicleSelectionController", 
    "absolute_import", 
    "collectIgnoredModeForAutoSelectVehicle", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getSettings", 
    "prbEntityProperty", 
    "setSettings", 
    "vehicleComparisonKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.CURRENT_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

current

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_LSVehicleSelectionController__consumeReturnFromBattle", 
    "_LSVehicleSelectionController__getFavoriteVehInvID", 
    "_LSVehicleSelectionController__onCurrentVehicleChanged", 
    "_itemsCache", 
    "_lsCtrl", 
    "activate", 
    "deactivate", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "prbEntity", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__consumeReturnFromBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__getFavoriteVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectModeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.collectIgnoredModeForAutoSelectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.setSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_vehicle_selection_controller.vehicleComparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- last_stand.gui.game_control.ls_vehicle_selection_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.game_control.ls_vehicle_selection_controller.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **INHERITS** -> last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__consumeReturnFromBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__onCurrentVehicleChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__getFavoriteVehInvID (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.game_control.ls_vehicle_selection_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)