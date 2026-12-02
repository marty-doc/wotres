# gui.battle_control.controllers.avatar_stats_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.avatar_stats_ctrl
- **Objects:** 12
- **Updated:** 2026-12-02 11:03:59

## Objects

### gui.battle_control.controllers.avatar_stats_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/avatar_stats_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AvatarStatsController", 
    "BATTLE_CTRL_ID", 
    "Event", 
    "IBattleController", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getControllerID", 
    "getStats", 
    "startControl", 
    "stopControl", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.avatar_stats_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.avatar_stats_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.avatar_stats_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.avatar_stats_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.avatar_stats_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.getStats (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController - **DECLARES_METHOD** -> gui.battle_control.controllers.avatar_stats_ctrl.AvatarStatsController.update (Runtime class dictionary)
- gui.battle_control.controllers.avatar_stats_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)