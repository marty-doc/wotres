# battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl
- **Objects:** 89
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_voip_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_CTRL_ID", 
    "BRVOIPController", 
    "CommandMapping", 
    "IBRVOIPController", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "ISettingsCore", 
    "SOUND", 
    "VOIP", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "g_keyEventHandlers", 
    "getKey", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ARENA_BONUS_TYPE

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BRVOIPController__VOIPManager", 
    "_BRVOIPController__handleKeyEvent", 
    "_BRVOIPController__isSoloPlayer", 
    "_BRVOIPController__onChannelAvailable", 
    "_BRVOIPController__restoreChannelState", 
    "_BRVOIPController__sessionProvider", 
    "_BRVOIPController__settingsCore", 
    "_BRVOIPController__subscribe", 
    "_BRVOIPController__tryActivateVOIP", 
    "_BRVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBRVOIPController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__VOIPManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__isSoloPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__restoreChannelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__tryActivateVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.getKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IBRVOIPController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__handleKeyEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__VOIPManager (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__restoreChannelState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__tryActivateVOIP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__onChannelAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BRVOIPController._BRVOIPController__isSoloPlayer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipSupported (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.toggleChannelConnection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isJoined (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.storages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.options (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl - **IMPORTS** -> VOIP (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)