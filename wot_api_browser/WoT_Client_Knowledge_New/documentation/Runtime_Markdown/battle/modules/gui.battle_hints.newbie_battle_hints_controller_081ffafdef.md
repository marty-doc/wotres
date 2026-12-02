# gui.battle_hints.newbie_battle_hints_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_hints.newbie_battle_hints_controller
- **Objects:** 170
- **Updated:** 2026-12-02 11:04:21

## Objects

### gui.battle_hints.newbie_battle_hints_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_hints/newbie_battle_hints_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "GAME", 
    "IConnectionManager", 
    "IItemsCache", 
    "INewbieBattleHintsController", 
    "ISettingsCache", 
    "ISettingsCore", 
    "LOG_WARNING", 
    "NEWBIE_HISTORY_MAX_BATTLES", 
    "NEWBIE_SETTINGS_MAX_BATTLES", 
    "NewbieBattleHintsController", 
    "NewbieBattleHintsHistory", 
    "NewbieClientHintModel", 
    "NewbieHintsShownUILogger", 
    "VariableState", 
    "_COMPLETED", 
    "_LOCKED", 
    "_MISSING", 
    "_PREFS_NAME", 
    "_ctrlLogger", 
    "_historyLogger", 
    "battleHintsModelsMgr", 
    "condition", 
    "configSchema", 
    "dependency", 
    "g_playerEvents", 
    "getLogger", 
    "hintSchema", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings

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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.GAME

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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager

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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache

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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache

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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore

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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.NEWBIE_HISTORY_MAX_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NEWBIE_SETTINGS_MAX_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_settings", 
    "_settingsCache", 
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.getDisplayCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.resetHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_battlesCount", 
    "_close", 
    "_connectionMgr", 
    "_create", 
    "_enabled", 
    "_history", 
    "_isCompleted", 
    "_itemsCache", 
    "_load", 
    "_onDisconnected", 
    "_onItemsCacheUpdated", 
    "_update", 
    "_updated", 
    "destroy", 
    "getDisplayCount", 
    "ifEnabled", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modelsMgr, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onItemsCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.getDisplayCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.ifEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newbieHintsCtrl", 
    "canBeShown", 
    "validate"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_hint", 
    "_onHintHide", 
    "_onHintShown", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.VariableState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_description"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller._COMPLETED

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller._PREFS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleHintsDisplayHistory

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller._ctrlLogger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller._historyLogger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.newbie_battle_hints_controller.condition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_hints.newbie_battle_hints_controller.g_playerEvents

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.newbie_battle_hints_controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._create (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._load (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._isCompleted (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.ifEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.reset (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.destroy (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._close (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onItemsCacheUpdated (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.VariableState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getVersion (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setVersion (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.settings (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.clear (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.isSynced (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.delSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.items (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.initialize (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.finalize (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintHide (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintShown (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **INHERITS** -> skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.resetHistory (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.url (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.canBeShown (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.validate (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller - **IMPORTS** -> hints.battle.manager (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.options (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.convert (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings - **DECLARES_METHOD** -> gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSessionSettings (Runtime class dictionary)