# gui.prebattle_hints.newbie_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prebattle_hints.newbie_controller
- **Objects:** 164
- **Updated:** 2026-12-02 11:15:51

## Objects

### gui.prebattle_hints.newbie_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prebattle_hints/newbie_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLES_TYPES", 
    "GAME", 
    "IConnectionManager", 
    "IItemsCache", 
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsController", 
    "IS_NEWBIE_MAX_BATTLES", 
    "ISettingsCache", 
    "ISettingsCore", 
    "NewbieHintModel", 
    "NewbiePrebattleHintsController", 
    "SETTINGS_SECTIONS", 
    "_COMPLETED_DISPLAY_COUNT", 
    "_DISABLE_HISTORY_THRESHOLD", 
    "_PREFS_CONFIRMATION", 
    "_PREFS_DISPLAY_COUNT", 
    "_PREFS_NAME", 
    "_logger", 
    "configSchema", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLogger", 
    "hintSchema", 
    "random", 
    "showPrebattleHintsConfirmWindow", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.newbie_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.newbie_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.prebattle_hints.newbie_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prebattle_hints.newbie_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IConnectionManager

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.prebattle_hints.newbie_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.newbie_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "isEnabled", 
    "onConfirmationWindowShown"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.IS_NEWBIE_MAX_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.newbie_controller.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.newbie_controller.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prebattle_hints.newbie_controller.NewbieHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "displayOrder", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbieHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbieHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbieHintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbieHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_NewbiePrebattleHintsController__connMgr", 
    "_NewbiePrebattleHintsController__hintsCtrl", 
    "_NewbiePrebattleHintsController__isUserSettingEnabled", 
    "_NewbiePrebattleHintsController__itemsCache", 
    "_NewbiePrebattleHintsController__onDisconnected", 
    "_NewbiePrebattleHintsController__onItemsCacheSynced", 
    "_NewbiePrebattleHintsController__onLobbyInited", 
    "_NewbiePrebattleHintsController__setDefaultPrefs", 
    "_NewbiePrebattleHintsController__settings", 
    "_NewbiePrebattleHintsController__settingsCache", 
    "fini", 
    "getHintToShow", 
    "hasHintToShow", 
    "isEnabled", 
    "onConfirmationWindowShown", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onConfirmationWindowShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.newbie_controller.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.newbie_controller._COMPLETED_DISPLAY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller._DISABLE_HISTORY_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller._PREFS_CONFIRMATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

confirmation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller._PREFS_DISPLAY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

display_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller._PREFS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prebattle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prebattle_hints.newbie_controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prebattle_hints.newbie_controller.hintSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.newbie_controller.showPrebattleHintsConfirmWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.prebattle_hints.newbie_controller.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller - **IMPORTS** -> random (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.setSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.update (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.getVersion (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.setVersion (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCache.settings (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.clear (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.getSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.isSynced (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCache.delSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IItemsCache.items (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IItemsCache.update (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IItemsCache.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IItemsCache.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.url (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.prebattle_hints.newbie_controller.ISettingsCore.options (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prebattle_hints.newbie_controller.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.NewbieHintModel - **INHERITS** -> hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.NewbieHintModel - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbieHintModel._reprArgs (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbieHintModel - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.NewbieHintModel.isEnabledFor (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.prebattle.newbie.schemas.NewbieHintSchema (Instance found in module global namespace)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.convert (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings - **DECLARES_METHOD** -> gui.prebattle_hints.newbie_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)