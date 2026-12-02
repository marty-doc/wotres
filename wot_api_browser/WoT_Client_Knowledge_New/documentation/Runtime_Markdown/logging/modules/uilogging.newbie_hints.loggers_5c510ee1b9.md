# uilogging.newbie_hints.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.newbie_hints.loggers
- **Objects:** 85
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.newbie_hints.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/newbie_hints/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AIM", 
    "BigWorld", 
    "CheckBoxState", 
    "DEFAULT_LOGGER_NAME", 
    "FEATURE_NEWBIE_HINTS", 
    "FEATURE_NEWBIE_HINTS_SETTINGS", 
    "GAME", 
    "IAppLoader", 
    "ISettingsCore", 
    "MetricsLogger", 
    "NEWBIE_HINTS_RETICLE_MAPPING", 
    "NEWBIE_SETTINGS_RETICLE_PARAMS", 
    "NewbieClientHintModel", 
    "NewbieHintsLogActions", 
    "NewbieHintsLogItems", 
    "NewbieHintsLogViews", 
    "NewbieHintsSettingsTooltipsUILogger", 
    "NewbieHintsSettingsUILogger", 
    "NewbieHintsShownUILogger", 
    "SETTINGS_CHECKBOX_KEYS_MAPPING", 
    "SettingsNewbieTooltips", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_ID_MAPPING", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "ifUILoggingEnabled", 
    "logging", 
    "noexcept", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.AIM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ARCADE", 
    "ARMOR_FLASHLIGHT", 
    "CONTOUR", 
    "SNIPER", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### uilogging.newbie_hints.loggers.CheckBoxState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLE", 
    "ENABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.CheckBoxState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.CheckBoxState"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.FEATURE_NEWBIE_HINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_hints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.FEATURE_NEWBIE_HINTS_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_hints_settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.GAME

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

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### uilogging.newbie_hints.loggers.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### uilogging.newbie_hints.loggers.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.newbie_hints.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.MetricsLogger"
}

### uilogging.newbie_hints.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.newbie_hints.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieClientHintModel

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

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Security and Validation

### uilogging.newbie_hints.loggers.NewbieHintsLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "APPLY", 
    "CLICK", 
    "WATCHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsLogActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsLogItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BTN_RESET_VIEWED_HINTS", 
    "CHECKBOX_INBATTLE_HINTS", 
    "CHECKBOX_PREBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS_RESET", 
    "TOOLTIP_SETTINGS_PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsLogItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsLogItems"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsLogViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "SETTINGS", 
    "SETTINGS_ARCADE", 
    "SETTINGS_SNIPER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.newbie_hints.loggers.NewbieHintsLogViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsLogViews"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_currentTooltip", 
    "_onHideTooltip", 
    "_onShowTooltip", 
    "_tooltipIdMapping", 
    "appLoader", 
    "finalize", 
    "initialize", 
    "tooltipMgr"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger._onHideTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger._onShowTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.tooltipMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onSettingsChanged", 
    "resetButtonClicked", 
    "settingsCore"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger.onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger.resetButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.NewbieHintsShownUILogger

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

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsShownUILogger._onHintHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsShownUILogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsShownUILogger._onHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsShownUILogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsShownUILogger.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsShownUILogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.NewbieHintsShownUILogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.NewbieHintsShownUILogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.SettingsNewbieTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "INBATTLE_HINTS", 
    "INBATTLE_HINTS_RESET", 
    "PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.SettingsNewbieTooltips._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.newbie_hints.loggers.SettingsNewbieTooltips"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.newbie_hints.loggers.TOOLTIPS_CONSTANTS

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

### uilogging.newbie_hints.loggers.TOOLTIP_MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.newbie_hints.loggers._logger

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

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.newbie_hints.loggers.ifUILoggingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.newbie_hints.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.newbie_hints.loggers.NewbieHintsShownUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsShownUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsShownUILogger.initialize (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsShownUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsShownUILogger.finalize (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsShownUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsShownUILogger._onHintHide (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsShownUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsShownUILogger._onHintShown (Runtime class dictionary)
- uilogging.newbie_hints.loggers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.newbie_hints.loggers.CheckBoxState - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.loggers.CheckBoxState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.loggers.CheckBoxState - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.CheckBoxState._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger.onSettingsChanged (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsUILogger.resetButtonClicked (Runtime class dictionary)
- uilogging.newbie_hints.loggers.AIM - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.newbie_hints.loggers.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.newbie_hints.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.newbie_hints.loggers.NewbieHintsLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogActions - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsLogActions._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.clearStorages (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.ISettingsCore.isReady (Runtime property descriptor)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.revertSettings (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.applySetting (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.fini (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.applyStorages (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.ISettingsCore.interfaceScale (Runtime property descriptor)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.packSettings (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.clear (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.ISettingsCore.serverSettings (Runtime property descriptor)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.init (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.previewSetting (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.getSetting (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.ISettingsCore.storages (Runtime property descriptor)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.ISettingsCore.options (Runtime property descriptor)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.applySettings (Runtime class dictionary)
- uilogging.newbie_hints.loggers.ISettingsCore - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.ISettingsCore.confirmChanges (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieClientHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieClientHintModel - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieClientHintModel.canBeShown (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieClientHintModel - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieClientHintModel.validate (Runtime class dictionary)
- uilogging.newbie_hints.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.finalize (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **DECLARES_PROPERTY** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.tooltipMgr (Runtime property descriptor)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger.initialize (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger._onShowTooltip (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsSettingsTooltipsUILogger._onHideTooltip (Runtime class dictionary)
- uilogging.newbie_hints.loggers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.newbie_hints.loggers.NewbieHintsLogItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogItems - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsLogItems._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.loggers.NewbieHintsLogViews - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogViews - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.loggers.NewbieHintsLogViews - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.NewbieHintsLogViews._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.newbie_hints.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.newbie_hints.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.newbie_hints.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.newbie_hints.loggers.SettingsNewbieTooltips - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.loggers.SettingsNewbieTooltips - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.loggers.SettingsNewbieTooltips - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.SettingsNewbieTooltips._member_type_ (Runtime class dictionary)
- uilogging.newbie_hints.loggers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- uilogging.newbie_hints.loggers - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.newbie_hints.loggers - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- uilogging.newbie_hints.loggers.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.changeSpace (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getWaitingWorker (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.createBattle (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.switchAccountEntity (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.attachCursor (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getAppStateID (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.fini (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.createLobby (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.detachCursor (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.showLobby (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getSpaceID (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.syncCursor (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.destroyLobby (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getDefBattleApp (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.init (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.getApp (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.handleKey (Runtime class dictionary)
- uilogging.newbie_hints.loggers.IAppLoader - **DECLARES_METHOD** -> uilogging.newbie_hints.loggers.IAppLoader.destroyBattle (Runtime class dictionary)