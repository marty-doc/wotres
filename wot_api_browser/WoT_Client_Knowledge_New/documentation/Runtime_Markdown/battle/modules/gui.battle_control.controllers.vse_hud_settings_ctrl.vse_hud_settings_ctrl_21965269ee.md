# gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl
- **Objects:** 53
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AllyListClientModel", 
    "BATTLE_CTRL_ID", 
    "BattleCommunicationModel", 
    "ChatModel", 
    "CountdownClientModel", 
    "EnemyListClientModel", 
    "Event", 
    "EventManager", 
    "IVSEHUDSettingsController", 
    "ItemSettingsTypes", 
    "MinimapClientModel", 
    "PrimaryObjectiveClientModel", 
    "ProgressCounterClientModel", 
    "RespawnHUDClientModel", 
    "SecondaryObjectiveClientModel", 
    "SettingsTypes", 
    "VSEHUDSettingsController", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "getPveHudLogger", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.AllyListClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "highlightElite", 
    "showFrags", 
    "showVehicleTypeIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BattleCommunicationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hide"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ChatModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hide"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "battleStartMessage", 
    "getBattleStartMessage", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "subheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getBattleStartMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EnemyListClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "highlightElite", 
    "showSpottedIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ItemSettingsTypes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.MinimapClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "animationDurationPerMeter", 
    "canToggleFullMap", 
    "maximumAnimationDuration", 
    "minimumAnimationDistance", 
    "minimumAnimationDuration", 
    "showGrid"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failure", 
    "failureIcon", 
    "failureSound", 
    "getFailure", 
    "getHeader", 
    "getSubheader", 
    "getSuccess", 
    "header", 
    "id", 
    "remindSound", 
    "remindTimers", 
    "startSound", 
    "subheader", 
    "success", 
    "successIcon", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getHeader", 
    "header", 
    "icon", 
    "id"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "battleOverHeader", 
    "battleOverSound", 
    "battleOverSubheader", 
    "dynamicRespawnHeader", 
    "dynamicRespawnSound", 
    "dynamicRespawnSubheader", 
    "getBattleOverHeader", 
    "getBattleOverSubheader", 
    "getDynamicRespawnHeader", 
    "getDynamicRespawnSubheader", 
    "getStaticRespawnHeader", 
    "getStaticRespawnSubheader", 
    "showLivesInAlliesList", 
    "showLivesInTankPanel", 
    "staticRespawnHeader", 
    "staticRespawnSound", 
    "staticRespawnSubheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failureSound", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "icon", 
    "id", 
    "startSound", 
    "subheader", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SettingsTypes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_eManager", 
    "_settings", 
    "getControllerID", 
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType._member_type_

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
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl._logger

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.AllyListClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BattleCommunicationModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ChatModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.MinimapClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getBattleStartMessage (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EnemyListClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSuccess (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getFailure (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event.clear (Runtime class dictionary)