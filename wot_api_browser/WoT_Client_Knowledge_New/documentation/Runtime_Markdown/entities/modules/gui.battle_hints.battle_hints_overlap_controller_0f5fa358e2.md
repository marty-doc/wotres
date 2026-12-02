# gui.battle_hints.battle_hints_overlap_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_hints.battle_hints_overlap_controller
- **Objects:** 141
- **Updated:** 2026-12-02 11:04:21

## Objects

### gui.battle_hints.battle_hints_overlap_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_hints/battle_hints_overlap_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_VIEW_ALIASES", 
    "BattleHintsOverlapController", 
    "Enum", 
    "HintScope", 
    "IAppLoader", 
    "IBattleHintsOverlapController", 
    "IBattleSessionProvider", 
    "NEWBIE_SETTINGS", 
    "OVERLAP_SETTINGS", 
    "SharedPage", 
    "WindowLayer", 
    "_logger", 
    "addSettings", 
    "dependency", 
    "g_playerEvents", 
    "getLogger", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BATTLE_VIEW_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 133, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_appLoader", 
    "_clear", 
    "_getBattlePageView", 
    "_onEmptyHintsQueue", 
    "_onHintShown", 
    "_sessionProvider", 
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._getBattlePageView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onEmptyHintsQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.HintScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCAL_STORY", 
    "NEWBIE", 
    "STORY_MODE", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.HintScope._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.HintScope"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader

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

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider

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

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "_SharedPage__destroyTimersListener", 
    "_SharedPage__handleBattleLoading", 
    "_SharedPage__handleCalloutDisplayEvent", 
    "_SharedPage__handleDeathCamHiddenEvent", 
    "_SharedPage__handleDeathCamSpectatorModeEvent", 
    "_SharedPage__handleHideBtnHint", 
    "_SharedPage__handleHideCursor", 
    "_SharedPage__handleHideExternals", 
    "_SharedPage__handleLobbyEvent", 
    "_SharedPage__handleShowBtnHint", 
    "_SharedPage__handleShowCursor", 
    "_SharedPage__handleShowExternals", 
    "_SharedPage__isOptionalComponentVisible", 
    "_SharedPage__onCrosshairViewChanged", 
    "_SharedPage__onKillCamStateChanged", 
    "_SharedPage__onSettingsChanged", 
    "_SharedPage__onSettingsReady", 
    "_SharedPage__prebattleHints", 
    "_SharedPage__setArtyShotIndicatorFlag", 
    "_SharedPage__settingsCore", 
    "_SharedPage__toggleDebugPiercingPanel", 
    "_addDefaultHitDirectionController", 
    "_canShowPostmortemTips", 
    "_changeCtrlMode", 
    "_dispose", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_hasBattleMessenger", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onDestroyTimerFinish", 
    "_onDestroyTimerStart", 
    "_onKillCamCtrlModeActivated", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemReload", 
    "_onPostMortemSwitched", 
    "_onRegisterFlashComponent", 
    "_onRespawnBaseMoving", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_processCallout", 
    "_processHint", 
    "_reloadPostmortem", 
    "_setComponentsVisibility", 
    "_setComponentsVisibilityWithFade", 
    "_setupLayout", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleGuiVisible", 
    "gameplay", 
    "hideEverythingButTimer", 
    "isGuiVisible", 
    "reload", 
    "restoreFromPrebattleHighlights", 
    "sessionProvider", 
    "setComponentsVisibilityWithFade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__destroyTimersListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleCalloutDisplayEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideExternals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleLobbyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowExternals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__isOptionalComponentVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onKillCamStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__toggleDebugPiercingPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._addDefaultHitDirectionController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._canShowPostmortemTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._changeCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleGUIToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleHelpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleRadialMenuCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsPersonalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._hasBattleMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onAvatarCtrlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamCtrlModeActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._processCallout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._processHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._reloadPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibilityWithFade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._startBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._stopBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._toggleGuiVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.hideEverythingButTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.isGuiVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.restoreFromPrebattleHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.setComponentsVisibilityWithFade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

**Additional Topics:** User Interface, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_hints.battle_hints_overlap_controller._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_hints.battle_hints_overlap_controller.addSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, hintScope, views)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_hints.battle_hints_overlap_controller.g_playerEvents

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_hints.battle_hints_overlap_controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.battle_hints.battle_hints_overlap_controller.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **INHERITS** -> skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._clear (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._getBattlePageView (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onEmptyHintsQueue (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintHidden (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onHintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_hints.battle_hints_overlap_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.Enum - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.Enum._member_type_ (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.Enum - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.Enum._convert (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.HintScope - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.HintScope - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.HintScope - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.HintScope._member_type_ (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemReload (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._toggleGuiVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStats (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._stopBattleSession (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._processHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._dispose (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._hasBattleMessenger (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._reloadPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._setupLayout (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._populate (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibility (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleHelpEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage.reload (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._changeCtrlMode (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._switchToPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage.isGuiVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._processCallout (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._startBattleSession (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleGUIToggled (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_hints.battle_hints_overlap_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.init (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)