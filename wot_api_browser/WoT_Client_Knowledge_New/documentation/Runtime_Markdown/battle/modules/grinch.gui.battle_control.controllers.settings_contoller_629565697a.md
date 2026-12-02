# grinch.gui.battle_control.controllers.settings_contoller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.settings_contoller
- **Objects:** 56
- **Updated:** 2026-12-02 11:00:23

## Objects

### grinch.gui.battle_control.controllers.settings_contoller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/settings_contoller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IOverrideSettingsController", 
    "ISettingsCache", 
    "ISettingsCore", 
    "OverrideSettingsController", 
    "ResMgr", 
    "_OverrideControlModel", 
    "_OverrideSettingsModel", 
    "_TabSettingsModel", 
    "_overrideControlSchema", 
    "_overrideSettingsSchema", 
    "_tabSettingsSchema", 
    "absolute_import", 
    "dependency", 
    "fields", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs", 
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.defaultTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache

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

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore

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

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__isOverridden", 
    "_OverrideSettingsController__isSettingsReady", 
    "_OverrideSettingsController__onSettingsChanged", 
    "_OverrideSettingsController__setOverrides", 
    "_OverrideSettingsController__settingsCache", 
    "_OverrideSettingsController__settingsCore", 
    "_OverrideSettingsController__unsubscribe", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__isSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__setOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.defaultTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.settings_contoller._OverrideControlModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "group", 
    "option", 
    "storage", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.settings_contoller._OverrideSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "overrides", 
    "tabSettings"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.settings_contoller._TabSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.update (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.fini (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getVersion (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setVersion (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.waitForSync (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.settings (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.clear (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.isSynced (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.init (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCache.delSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> section2dict (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller._TabSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.isReady (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.fini (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.packSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.clear (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.init (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.getSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.storages (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.options (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.getCtrlScope (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.defaultTab (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.disabledTabs (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller._OverrideSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller._OverrideControlModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__setOverrides (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.defaultTab (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__unsubscribe (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__isSettingsReady (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.settings_contoller - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)