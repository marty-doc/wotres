# gui.battle_control.controllers.spectator_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.spectator_ctrl
- **Objects:** 63
- **Updated:** 2026-12-02 11:04:15

## Objects

### gui.battle_control.controllers.spectator_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/spectator_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "DeathCamEvent", 
    "EPIC_CONSTS", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "ISpectatorViewListener", 
    "SPECTATOR_MODE", 
    "SpectatorViewController", 
    "ViewComponentsController", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.spectator_ctrl.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.DeathCamEvent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.spectator_ctrl.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.DeathCamEvent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.spectator_ctrl.EPIC_CONSTS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.spectator_ctrl.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateSpeedLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener.updateSpeedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSpeedLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.spectator_ctrl.SPECTATOR_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FOLLOW", 
    "FREECAM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SpectatorViewController__getViewMode", 
    "_sessionProvider", 
    "freeCamMoved", 
    "freeCamSpeedLevelChanged", 
    "freeCamVerticalMoved", 
    "getControllerID", 
    "getCurrentSpeedGear", 
    "markerWasHovered", 
    "spectatorViewMode", 
    "spectatorViewModeChanged", 
    "startControl", 
    "stopControl", 
    "toggleFollowHint"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController._SpectatorViewController__getViewMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamMoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamSpeedLevelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSpeedLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicle Physics and Movement

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamVerticalMoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.getCurrentSpeedGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicle Physics and Movement

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.markerWasHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.spectatorViewMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.spectatorViewModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.toggleFollowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toggle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.SpectatorViewController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.spectator_ctrl.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.spectator_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spectator_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

## Relationships

- gui.battle_control.controllers.spectator_ctrl.SPECTATOR_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.spectator_ctrl.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.DeathCamEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.DeathCamEvent.EventType (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.DeathCamEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.DeathCamEvent.State (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.ISpectatorViewListener.updateSpeedLevel (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.spectator_ctrl.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.spectator_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.spectatorViewMode (Runtime property descriptor)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.toggleFollowHint (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.markerWasHovered (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamSpeedLevelChanged (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.getCurrentSpeedGear (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamMoved (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.spectatorViewModeChanged (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController._SpectatorViewController__getViewMode (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.freeCamVerticalMoved (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl.SpectatorViewController - **DECLARES_METHOD** -> gui.battle_control.controllers.spectator_ctrl.SpectatorViewController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.spectator_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)