# gui.battle_control.controllers.progress_circle_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.progress_circle_ctrl
- **Objects:** 51
- **Updated:** 2026-12-02 11:04:12

## Objects

### gui.battle_control.controllers.progress_circle_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/progress_circle_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "EPIC_CONSTS", 
    "Event", 
    "IBattleController", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PROGRESS_CIRCLE_TYPE", 
    "ProgressTimerController", 
    "ProgressTimerPlugin", 
    "REPAIR_COMPLETE_BLOCKED_DELAY", 
    "REPAIR_POINT_ACTION", 
    "SECTOR_BASE_ACTION", 
    "SectorBasePlugin", 
    "StepRepairPlugin", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "partial", 
    "round", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.progress_circle_ctrl.EPIC_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController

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

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.progress_circle_ctrl.PROGRESS_CIRCLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getControllerID", 
    "getPlayerCircleState", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getPlayerCircleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_cooldownCallback", 
    "_getTime", 
    "_hideAll", 
    "_onPostMortemSwitched", 
    "_onRespawnVisibility", 
    "_onVehicleStateUpdated", 
    "_startCooldownCallback", 
    "_stopTimerCallback", 
    "fini", 
    "getPlayerState", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._cooldownCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._hideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onRespawnVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._startCooldownCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._stopTimerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.getPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.REPAIR_COMPLETE_BLOCKED_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.REPAIR_POINT_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BECOME_DISABLED", 
    "BECOME_READY", 
    "CANCEL_REPAIR", 
    "COMPLETE_REPAIR", 
    "COOLDOWN", 
    "COOLDOWN_AFTER_COMPLETE", 
    "ENTER_WHILE_CD", 
    "ENTER_WHILE_FULL", 
    "LEAVE_WHILE_CD", 
    "REPAIR_STEP", 
    "RESTART_REPAIR", 
    "START_REPAIR"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SECTOR_BASE_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAPTURED", 
    "COOLDOWN", 
    "ENTER", 
    "ENTER_WHILE_CD", 
    "LEAVE", 
    "LEAVE_WHILE_CD", 
    "RESUME"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SectorBasePlugin__stopBlockState", 
    "_action", 
    "_hideAll", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._SectorBasePlugin__stopBlockState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, basePointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._hideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StepRepairPlugin__delayedCooldown", 
    "_StepRepairPlugin__onSpectatorModeChanged", 
    "_action", 
    "_hideAll", 
    "_onRespawnVisibility", 
    "_stopTimerCallback", 
    "fini", 
    "getPlayerState", 
    "start"
  ], 
  "bases": [
    "gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__delayedCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__onSpectatorModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime, percentageHealed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._hideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._onRespawnVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._stopTimerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.getPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.progress_circle_ctrl.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.progress_circle_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.progress_circle_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.progress_circle_ctrl.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **INHERITS** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._onRespawnVisibility (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__onSpectatorModeChanged (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._action (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._StepRepairPlugin__delayedCooldown (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin.getPlayerState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.StepRepairPlugin._stopTimerCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getPlayerCircleState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.PROGRESS_CIRCLE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.progress_circle_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onRespawnVisibility (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onPostMortemSwitched (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._startCooldownCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._getTime (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._cooldownCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin.getPlayerState (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin._stopTimerCallback (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **INHERITS** -> gui.battle_control.controllers.progress_circle_ctrl.ProgressTimerPlugin (Runtime class __bases__)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.fini (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin.start (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._hideAll (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._action (Runtime class dictionary)
- gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin - **DECLARES_METHOD** -> gui.battle_control.controllers.progress_circle_ctrl.SectorBasePlugin._SectorBasePlugin__stopBlockState (Runtime class dictionary)