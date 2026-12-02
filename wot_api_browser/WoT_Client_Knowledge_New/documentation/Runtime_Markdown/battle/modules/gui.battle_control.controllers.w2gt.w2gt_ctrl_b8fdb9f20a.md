# gui.battle_control.controllers.w2gt.w2gt_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.w2gt.w2gt_ctrl
- **Objects:** 103
- **Updated:** 2026-12-02 11:04:19

## Objects

### gui.battle_control.controllers.w2gt.w2gt_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_PERIOD", 
    "ArenaType", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ClientActionMessage", 
    "Event", 
    "EventManager", 
    "ISettingsCore", 
    "IW2GTBattleController", 
    "IW2GTGameController", 
    "R", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "ResponseCodes", 
    "VEHICLE_CLASS_NAME", 
    "W2GTBattleController", 
    "W2GTDataMgr", 
    "W2GTPlugin", 
    "W2gtProgress", 
    "_DEFAULT_VEHICLE_ROLE", 
    "_NOT_MODIFIED_CODE", 
    "_RequestState", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "enum", 
    "g_messengerEvents", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.Event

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "isActive", 
    "isArenaSuitable", 
    "onStageChanged"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isArenaSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getProgress", 
    "getTips", 
    "isEnabled", 
    "isEnabledByServer", 
    "saveProgress", 
    "w2gtConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryName, gameplayID, vehRole, vehLevel, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabledByServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.saveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_W2GTBattleController__clear", 
    "_W2GTBattleController__getVehicleRole", 
    "_W2GTBattleController__onPluginStageChanged", 
    "_W2GTBattleController__onServerSettingsSyncCompleted", 
    "_W2GTBattleController__sendClientMessages", 
    "_W2GTBattleController__settingsCore", 
    "_W2GTBattleController__tryInitializeData", 
    "_W2GTBattleController__tryRun", 
    "_W2GTBattleController__w2gtGameCtrl", 
    "getControllerID", 
    "invalidateArenaInfo", 
    "invalidatePeriodInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "isActive", 
    "isArenaSuitable", 
    "setPeriodInfo", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__getVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onPluginStageChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageID, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onServerSettingsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__sendClientMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryInitializeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isArenaSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2GTDataMgr__readData", 
    "_W2GTDataMgr__readZones", 
    "config", 
    "destroy", 
    "init", 
    "progress", 
    "zones"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readZones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, progress, w2gtConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.zones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_W2GTPlugin__addSubPlugin", 
    "_W2GTPlugin__changeSubPlugin", 
    "_W2GTPlugin__destroyWaitedSubPlugins", 
    "_W2GTPlugin__getInitialStage", 
    "_W2GTPlugin__notify", 
    "_W2GTPlugin__onSubPluginStageChanged", 
    "_W2GTPlugin__removeSubPlugin", 
    "_W2GTPlugin__setupStage", 
    "_W2GTPlugin__updateStage", 
    "_W2GTPlugin__updateSubPlugin", 
    "clear", 
    "initialize", 
    "setDestroyed", 
    "updatePeriod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__addSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPluginCls, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__changeSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__getInitialStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__removeSubPlugin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__setupStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateSubPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, stageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataMgr, period, periodStartTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.setDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "isCapable", 
    "replace"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.isCapable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl._NOT_MODIFIED_CODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

304

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IN_PROGRESS", 
    "NONE", 
    "RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl._logger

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.w2gt.w2gt_ctrl.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__changeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__addSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.setDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__removeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__notify (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__getInitialStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__setupStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress - **INHERITS** -> gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.isCapable (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.asDict (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.replace (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabledByServer (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getProgress (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.saveProgress (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getTips (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.w2gtConfig (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.zones (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.progress (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.config (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readZones (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IW2GTBattleController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onServerSettingsSyncCompleted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryInitializeData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__getVehicleRole (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__sendClientMessages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryRun (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.w2gt.w2gt_ctrl.Event.clear (Runtime class dictionary)